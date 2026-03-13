import { useEffect, useState } from "react"
import { useUser } from "@clerk/clerk-react"
import { getNotifications } from "../hooks/notificationApi"

export default function NotificationBell(){

 const { user } = useUser()

 const [notes,setNotes] = useState([])
 const [open,setOpen] = useState(false)

 useEffect(()=>{

  if(!user) return

  getNotifications(user.id).then(setNotes)

 },[user])

 return(

  <div className="relative">

   {/* Bell Icon */}

   <button
    onClick={()=>setOpen(!open)}
    className="text-xl relative"
   >

    🔔

    {notes.length>0 && (
      <span className="absolute -top-2 -right-2 bg-red-500 text-xs px-1 rounded">
        {notes.length}
      </span>
    )}

   </button>


   {/* Notification Dropdown */}

   {open && (

    <div className="absolute right-0 mt-3 w-72 bg-gray-900 border border-gray-700 rounded shadow-lg p-4">

     {notes.length===0 && (
      <p className="text-gray-400">No notifications</p>
     )}

     {notes.map(n=>(
      
      <div key={n._id} className="border-b border-gray-700 py-2">

       {n.type==="friend_request" && (
        <p>{n.from} sent a friend request</p>
       )}

       {n.type==="request_accepted" && (
        <p>{n.from} accepted your request</p>
       )}

      </div>

     ))}

    </div>

   )}

  </div>

 )

}