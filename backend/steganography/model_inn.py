import torch
import torch.nn as nn
import torch.nn.functional as F
from steganography.modules import ActNorm2d, InvertibleConv1x1
from steganography.utils import split_feature


# --------------------------------------------------
# Coupling Layer
# --------------------------------------------------

class Coupling(nn.Module):
    def __init__(self, channels, hidden_channels=256):
        super().__init__()

        self.net = nn.Sequential(
            nn.Conv2d(channels // 2, hidden_channels, 3, padding=1),
            nn.ReLU(inplace=True),
            nn.Conv2d(hidden_channels, hidden_channels, 1),
            nn.ReLU(inplace=True),
            nn.Conv2d(hidden_channels, channels, 3, padding=1),
        )

    def forward(self, x, reverse=False):
        x1, x2 = split_feature(x, "split")
        h = self.net(x1)
        shift, scale = split_feature(h, "cross")
        scale = torch.sigmoid(scale + 2.0)

        if not reverse:
            x2 = (x2 + shift) * scale
        else:
            x2 = (x2 / scale) - shift

        return torch.cat([x1, x2], dim=1)


# --------------------------------------------------
# Flow Step
# --------------------------------------------------

class FlowStep(nn.Module):
    def __init__(self, channels):
        super().__init__()
        self.actnorm = ActNorm2d(channels)
        self.invconv = InvertibleConv1x1(channels, LU_decomposed=True)
        self.coupling = Coupling(channels)

    def forward(self, x, reverse=False):
        if not reverse:
            x, _ = self.actnorm(x, logdet=0, reverse=False)
            x, _ = self.invconv(x, logdet=0, reverse=False)
            x = self.coupling(x)
        else:
            x = self.coupling(x, reverse=True)
            x, _ = self.invconv(x, logdet=0, reverse=True)
            x, _ = self.actnorm(x, logdet=0, reverse=True)
        return x


# --------------------------------------------------
# INN Network
# --------------------------------------------------

class INN(nn.Module):
    def __init__(self, image_shape=(128,128,1), hidden_channels=256, K=16, L=3):
        super().__init__()

        H, W, C = image_shape
        self.blocks = nn.ModuleList()

        for _ in range(L):
            C *= 4
            block = nn.ModuleList([FlowStep(C) for _ in range(K)])
            self.blocks.append(block)

    def squeeze(self, x):
        B,C,H,W = x.shape
        x = x.view(B,C,H//2,2,W//2,2)
        x = x.permute(0,1,3,5,2,4)
        return x.reshape(B,C*4,H//2,W//2)

    def unsqueeze(self, x):
        B,C,H,W = x.shape
        x = x.view(B,C//4,2,2,H,W)
        x = x.permute(0,1,4,2,5,3)
        return x.reshape(B,C//4,H*2,W*2)

    def forward(self, x, reverse=False):
        if not reverse:
            for block in self.blocks:
                x = self.squeeze(x)
                for flow in block:
                    x = flow(x)
            return x  # single latent tensor

        else:
            for block in reversed(self.blocks):
                for flow in reversed(block):
                    x = flow(x, reverse=True)
                x = self.unsqueeze(x)
            return x