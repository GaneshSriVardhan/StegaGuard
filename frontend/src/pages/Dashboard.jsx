import { UserButton } from "@clerk/clerk-react";
import { useNavigate } from "react-router-dom";
import useSyncUser from "../hooks/useSyncUser"
import NotificationBell from "../components/NotificationBell"

export default function Dashboard() {

  const navigate = useNavigate();
  useSyncUser();
  return (
    <div className="min-h-screen text-white">

      {/* Navbar */}
      <nav className="flex justify-between items-center px-10 py-4 border-b border-gray-700">

        <h1 className="text-2xl font-bold text-indigo-400">
          StegaGuard
        </h1>

        <NotificationBell/>

        <UserButton afterSignOutUrl="/" />

      </nav>

      {/* Intro Section */}
      <div className="text-center mt-20 px-6">

        <h2 className="text-4xl font-bold mb-6">
          Secure Communication Through Steganography
        </h2>

        <p className="text-gray-300 max-w-2xl mx-auto mb-12">
          StegaGuard allows you to hide encrypted messages inside images
          using post-quantum cryptography and advanced steganography.
          Share secrets safely with your trusted friends.
        </p>

      </div>

      {/* Buttons */}
      <div className="flex justify-center gap-10 mt-10">

        <button
          onClick={() => navigate("/friends")}
          className="bg-indigo-600 hover:bg-indigo-700 px-8 py-4 rounded-xl text-lg font-semibold"
        >
          Friends
        </button>

        <button
          onClick={() => navigate("/encode")}
          className="bg-green-600 hover:bg-green-700 px-8 py-4 rounded-xl text-lg font-semibold"
        >
          Encode
        </button>

        <button
          onClick={() => navigate("/decode")}
          className="bg-purple-600 hover:bg-purple-700 px-8 py-4 rounded-xl text-lg font-semibold"
        >
          Decode
        </button>

      </div>

    </div>
  );
}