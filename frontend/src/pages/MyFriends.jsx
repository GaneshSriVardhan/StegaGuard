
import {useEffect,useState} from "react"
import {useUser} from "@clerk/clerk-react"
import {getFriends,removeFriend} from "../hooks/friendsApi"
import {toast} from "react-toastify"

export default function MyFriends(){

 const {user}=useUser()
 const [friends,setFriends]=useState([])

 const myEmail=user?.primaryEmailAddress?.emailAddress

 useEffect(()=>{

 if(!myEmail) return

 getFriends(myEmail).then(setFriends)

 },[myEmail])


 const handleRemove=async(email)=>{

 await removeFriend(myEmail,email)

 toast.info("Friend removed")

 setFriends(prev=>
 prev.filter(f=>
 !(f.senderEmail===email || f.receiverEmail===email)
 )
 )

 }


 if(friends.length===0)
 return <p>No Friends</p>


 return(

 <div>

 {friends.map(f=>{

 const email=f.senderEmail===myEmail
 ?f.receiverEmail
 :f.senderEmail

 return(

 <div key={f._id} className="flex justify-between bg-gray-800 px-4 py-2 rounded mb-3">

 <span>{email}</span>

 <button
 className="bg-red-600 px-3 py-1 rounded text-sm"
 onClick={()=>handleRemove(email)}
 >
 Remove
 </button>

 </div>

 )

 })}

 </div>

 )

}
