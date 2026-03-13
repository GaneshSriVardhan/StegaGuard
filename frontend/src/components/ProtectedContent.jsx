import { SignedIn, SignedOut, SignInButton, UserButton } from "@clerk/clerk-react";

export default function Home() {

  return (
    <div className="min-h-screen flex flex-col items-center justify-center text-center px-6">

      <h1 className="text-6xl md:text-7xl font-bold mb-6">
        StegaGuard
      </h1>

      <SignedIn>

        <div className="space-y-6">

          <p className="text-xl text-gray-300">
            You're signed in!
          </p>

          <UserButton afterSignOutUrl="/" />

          <a
            href="/dashboard"
            className="inline-block px-8 py-4 bg-indigo-600 hover:bg-indigo-500 rounded-xl font-medium"
          >
            Go to Dashboard
          </a>

        </div>

      </SignedIn>

      <SignedOut>

        <div className="space-y-6">

          <p className="text-xl text-gray-300 mb-2">
            Hide messages in images with secure steganography
          </p>
          <p className="text-gray-400 mb-4">
            Get started in seconds
          </p>

          <SignInButton mode="redirect">

            <button className="px-10 py-4 bg-indigo-600 hover:bg-indigo-500 rounded-xl font-medium text-lg">

              Sign In / Sign Up

            </button>

          </SignInButton>

        </div>

      </SignedOut>

    </div>
  );
}