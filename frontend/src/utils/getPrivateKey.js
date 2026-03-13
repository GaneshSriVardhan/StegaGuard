export default function getPrivateKeys(email){

 console.log("Searching keys for:", email)

 return new Promise((resolve,reject)=>{

  const request = indexedDB.open("StegaGuardKeys",1)

  request.onerror = function(){
   reject("IndexedDB open failed")
  }

  request.onsuccess = function(event){

   const db = event.target.result

   const tx = db.transaction("keys","readonly")

   const store = tx.objectStore("keys")

   const getReq = store.get(email)

   getReq.onerror = function(){
    reject("Failed to retrieve keys")
   }

   getReq.onsuccess = function(){

    const data = getReq.result

    console.log("IndexedDB result:", data)

    if(data){

     resolve({
      kyberPrivateKey: data.kyberPrivateKey,
      dilithiumPrivateKey: data.dilithiumPrivateKey
     })

    }else{

     console.error("Keys not found")

     resolve(null)

    }

   }

  }

 })

}