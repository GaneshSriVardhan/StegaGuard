const API="http://127.0.0.1:8000/api"

export const getUsers=async()=>{

 const r=await fetch(`${API}/users`)
 return r.json()

}

export const sendRequest=async(senderEmail,receiverEmail)=>{

 await fetch(`${API}/send-request`,{
  method:"POST",
  headers:{"Content-Type":"application/json"},
  body:JSON.stringify({senderEmail,receiverEmail})
 })

}

export const getRequests=async(email)=>{

 const r=await fetch(`${API}/requests/${email}`)
 return r.json()

}

export const acceptRequest=async(senderEmail,receiverEmail)=>{

 await fetch(`${API}/accept`,{
  method:"POST",
  headers:{"Content-Type":"application/json"},
  body:JSON.stringify({senderEmail,receiverEmail})
 })

}


export const rejectRequest=async(senderEmail,receiverEmail)=>{

 await fetch(`${API}/reject`,{
  method:"POST",
  headers:{"Content-Type":"application/json"},
  body:JSON.stringify({senderEmail,receiverEmail})
 })

}


export const getFriends=async(email)=>{

 const r=await fetch(`${API}/friends/${email}`)
 return r.json()

}

export const removeFriend=async(senderEmail,receiverEmail)=>{

 await fetch(`${API}/remove`,{
  method:"POST",
  headers:{"Content-Type":"application/json"},
  body:JSON.stringify({senderEmail,receiverEmail})
 })

}