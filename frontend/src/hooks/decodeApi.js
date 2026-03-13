const API="http://127.0.0.1:8000/api"


export const getMessages = async(email)=>{

 const r = await fetch(`${API}/messages/${email}`)

 return r.json()

}


export const decodeMessage = async(data)=>{

 console.log("Sending decode data:", data)

 const r = await fetch(`${API}/decode`,{

  method:"POST",

  headers:{
   "Content-Type":"application/json"
  },

  body:JSON.stringify(data)

 })

 return r.json()

}