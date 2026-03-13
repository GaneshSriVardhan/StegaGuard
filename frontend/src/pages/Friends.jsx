import {useState} from "react"
import {UserButton} from "@clerk/clerk-react"

import SendRequests from "./SendRequests"
import FriendRequests from "./FriendRequests"
import MyFriends from "./MyFriends"

export default function Friends(){

const [tab,setTab]=useState("send")

return(

<div className="min-h-screen text-white">

<nav className="flex justify-between items-center px-6 py-3 border-b border-gray-700">

<h1 className="text-xl font-bold text-indigo-400">
StegaGuard
</h1>

<UserButton/>

</nav>

<div className="max-w-4xl mx-auto px-4 mt-6">

<div className="flex gap-6 border-b border-gray-700 pb-2 mb-6">

<button onClick={()=>setTab("send")}>
Send Requests
</button>

<button onClick={()=>setTab("requests")}>
Requests
</button>

<button onClick={()=>setTab("friends")}>
My Friends
</button>

</div>

{tab==="send" && <SendRequests/>}
{tab==="requests" && <FriendRequests/>}
{tab==="friends" && <MyFriends/>}

</div>

</div>

)

}