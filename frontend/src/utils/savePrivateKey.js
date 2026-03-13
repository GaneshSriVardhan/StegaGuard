export default function savePrivateKey(email, kyberPrivateKey, dilithiumPrivateKey) {

  const request = indexedDB.open("StegaGuardKeys", 1);

  request.onupgradeneeded = function (event) {

    const db = event.target.result;

    db.createObjectStore("keys", { keyPath: "email" });

  };

  request.onsuccess = function (event) {

    const db = event.target.result;

    const tx = db.transaction("keys", "readwrite");

    const store = tx.objectStore("keys");

    store.put({
      email: email,
      kyberPrivateKey: kyberPrivateKey,
      dilithiumPrivateKey: dilithiumPrivateKey
    });

  };

}