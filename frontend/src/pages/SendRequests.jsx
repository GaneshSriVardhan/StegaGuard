
import { useEffect, useState } from "react"
import { useUser } from "@clerk/clerk-react"
import { getUsers, sendRequest, getFriends, getRequests } from "../hooks/friendsApi"
import UserCard from "../components/UserCard"
import { toast } from "react-toastify"

export default function SendRequests(){

 const { user } = useUser()

 const [users,setUsers]=useState([])
 const [friends,setFriends]=useState([])
 const [requests,setRequests]=useState([])
 const [search,setSearch]=useState("")

 const myEmail=user?.primaryEmailAddress?.emailAddress

 useEffect(()=>{

  if(!myEmail) return

  getUsers().then(setUsers)
  getFriends(myEmail).then(setFriends)
  getRequests(myEmail).then(setRequests)

 },[myEmail])


 const isFriend=(email)=>{
  return friends.some(f=>
   (f.senderEmail===email && f.receiverEmail===myEmail) ||
   (f.receiverEmail===email && f.senderEmail===myEmail)
  )
 }


 const requestExists=(email)=>{
  return requests.some(r=>
   (r.senderEmail===myEmail && r.receiverEmail===email) ||
   (r.senderEmail===email && r.receiverEmail===myEmail)
  )
 }


 const filtered=users.filter(u=>{

  if(!myEmail) return false

  const email=u.email

  return(
   email!==myEmail &&
   !isFriend(email) &&
   !requestExists(email) &&
   email.toLowerCase().includes(search.toLowerCase())
  )

 })


 const handleSend=async(email)=>{

  await sendRequest(myEmail,email)

  toast.success("Friend request sent")

  setUsers(prev=>prev.filter(u=>u.email!==email))

 }


 return(

 <div>

<input
className="w-full text-black px-3 py-2 mb-4 rounded"
placeholder="Search email"
value={search}
onChange={(e)=>setSearch(e.target.value)}
/>

{filtered.length===0 && <p>No Users</p>}

{filtered.map(u=>(

<UserCard
key={u.email}
email={u.email}
button
label="Send Request"
action={()=>handleSend(u.email)}
/>

))}

 </div>

 )

}
