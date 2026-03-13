import { BrowserRouter, Routes, Route } from "react-router-dom";
import { SignedIn, SignedOut, RedirectToSignIn } from "@clerk/clerk-react";

import { ToastContainer } from "react-toastify" 
import "react-toastify/dist/ReactToastify.css"

import ParticlesBackground from "./components/ParticlesBackground";
import ProtectedContent from "./components/ProtectedContent";
import Dashboard from "./pages/Dashboard";
import Home from "./pages/Home";
import SignInPage from "./pages/SignInPage";
import SignUpPage from "./pages/SignUpPage";
import Friends from "./pages/Friends"
import Encode from "./pages/Encode";
import Decode from "./pages/Decodee";

function App() {
  return (
    <BrowserRouter>

      <div className="relative min-h-screen overflow-hidden bg-black">

        {/* AI Particle Background */}
        <ParticlesBackground />

        <ToastContainer position="top-right" autoClose={2000} />

        {/* App Content */}
        <div className="relative z-10 min-h-screen">

          <Routes>

            <Route path="/" element={<Home />} />

            <Route path="/dashboard" element={<Dashboard />} />

            <Route path="/sign-in" element={<SignInPage />} />

            <Route path="/sign-up" element={<SignUpPage />} />

            <Route path="/friends" element={<Friends />} />

            <Route path="/encode" element={<Encode />} />

            <Route path="/decode" element={<Decode />} />

            <Route path="*" element={<Home />} />

          </Routes>

        </div>

      </div>

    </BrowserRouter>
  );
}

export default App;