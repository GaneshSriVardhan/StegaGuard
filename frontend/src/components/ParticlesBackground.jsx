import { useEffect, useState } from "react";
import Particles, { initParticlesEngine } from "@tsparticles/react";
import { loadSlim } from "@tsparticles/slim";

export default function ParticlesBackground() {

  const [init, setInit] = useState(false);

  useEffect(() => {
    initParticlesEngine(async (engine) => {
      await loadSlim(engine);
    }).then(() => {
      setInit(true);
    });
  }, []);

  if (!init) return null;

  return (
    <div
      style={{
        position: "fixed",
        inset: 0,
        zIndex: 0
      }}
    >

      {/* Neural grid */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          backgroundImage:
            "linear-gradient(rgba(99,102,241,0.08) 1px, transparent 1px), linear-gradient(90deg, rgba(99,102,241,0.08) 1px, transparent 1px)",
          backgroundSize: "40px 40px"
        }}
      />

      <Particles
        id="tsparticles"
        style={{
          position: "absolute",
          inset: 0
        }}
        options={{
          background: { color: "transparent" },

          fpsLimit: 60,

          particles: {
            number: {
              value: 350,   // 🔥 more particles
              density: {
                enable: true,
                area: 800
              }
            },

            color: {
              value: ["#6366f1", "#3b82f6", "#a855f7"]
            },

            links: {
              enable: true,
              distance: 140,
              color: "#6366f1",
              opacity: 0.55,  // brighter connections
              width: 1.3
            },

            move: {
              enable: true,
              speed: 0.45,
              direction: "none"
            },

            size: {
              value: { min: 2.5, max: 6 }  // bigger nodes
            },

            opacity: {
              value: { min: 0.7, max: 1 }
            }
          },

          interactivity: {
            events: {
              onHover: {
                enable: true,
                mode: "push"
              },
              onClick: {
                enable: true,
                mode: "push"
              }
            },

            modes: {
              repulse: {
                distance: 150
              },

              push: {
                quantity: 8
              }
            }
          },

          detectRetina: true
        }}
      />

    </div>
  );
}