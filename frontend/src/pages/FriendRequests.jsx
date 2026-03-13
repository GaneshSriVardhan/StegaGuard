
import {useEffect,useState} from "react"
import {useUser} from "@clerk/clerk-react"
import {getRequests,acceptRequest,rejectRequest} from "../hooks/friendsApi"
import {toast} from "react-toastify"

export default function FriendRequests(){

 const {user}=useUser()
 const [reqs,setReqs]=useState([])

 const myEmail=user?.primaryEmailAddress?.emailAddress

 useEffect(()=>{

  if(!myEmail) return

  getRequests(myEmail).then(setReqs)

 },[myEmail])


 const handleAccept=async(sender)=>{

  await acceptRequest(sender,myEmail)

  toast.success("Friend request accepted")

  setReqs(prev =>
    prev.filter(r =>
      !(r.senderEmail===sender && r.receiverEmail===myEmail)
    )
  )

 }


 const handleReject=async(sender)=>{

  await rejectRequest(sender,myEmail)

  toast.info("Friend request rejected")

  setReqs(prev =>
    prev.filter(r =>
      !(r.senderEmail===sender && r.receiverEmail===myEmail)
    )
  )

 }


 const incoming=reqs.filter(r=>r.receiverEmail===myEmail)

 if(incoming.length===0)
 return <p>No Requests</p>


 return(

 <div>

 {incoming.map(r=>(

 <div
 key={r._id}
 className="flex justify-between bg-gray-800 px-4 py-2 rounded mb-3"
 >

 <span>{r.senderEmail}</span>

 <div className="flex gap-3">

<button
className="bg-green-600 px-3 py-1 rounded text-sm"
onClick={()=>handleAccept(r.senderEmail)}
>
Accept
</button>

<button
className="bg-red-600 px-3 py-1 rounded text-sm"
onClick={()=>handleReject(r.senderEmail)}
>
Reject
</button>

</div>

 </div>

 ))}

 </div>

 )

}
