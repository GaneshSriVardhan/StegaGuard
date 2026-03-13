import { useUser } from "@clerk/clerk-react";
import { useEffect } from "react";
import savePrivateKey from "../utils/savePrivateKey";

export default function useSyncUser() {

  const { user } = useUser();

  useEffect(() => {

    if (!user) return;

    const email = user.primaryEmailAddress.emailAddress;

    const alreadySynced = localStorage.getItem("syncedUser");

    if (alreadySynced === email) return;

    const syncUser = async () => {

      try {

        const response = await fetch("http://127.0.0.1:8000/api/create-user", {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            clerkId: user.id,
            firstName: user.firstName,
            lastName: user.lastName,
            email: email
          })
        });

        const data = await response.json();

        // store keys in IndexedDB
        if (data.kyberPrivateKey && data.dilithiumPrivateKey) {

          await savePrivateKey(
            email,
            data.kyberPrivateKey,
            data.dilithiumPrivateKey
          );

        }

        localStorage.setItem("syncedUser", email);

      } catch (error) {

        console.error("User sync failed", error);

      }

    };

    syncUser();

  }, [user]);

}