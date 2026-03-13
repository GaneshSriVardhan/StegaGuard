import { useEffect,useState } from "react"
import { useUser } from "@clerk/clerk-react"
import { getMessages } from "../hooks/decodeApi"
import { decodeMessage } from "../hooks/decodeApi"
import getPrivateKey from "../utils/getPrivateKey"
import { toast } from "react-toastify"

export default function Decode(){

const {user} = useUser()

const [messages,setMessages] = useState([])
const [decoded,setDecoded] = useState({})
const [loading,setLoading] = useState(null)

const myEmail = user?.primaryEmailAddress?.emailAddress


useEffect(()=>{

 if(!myEmail) return

 getMessages(myEmail).then(setMessages)

},[myEmail])


const handleDecode = async(msg)=>{

 setLoading(msg._id)

 try{

  const keys = await getPrivateKey(myEmail)

    const sk = keys.kyberPrivateKey

  console.log("Private key from IndexedDB:", sk)

  if(!sk){

   toast.error("Private key not found in IndexedDB")
   setLoading(null)
   return

  }

  console.log("Sending secret key length:", sk.length)

  const result = await decodeMessage({

   imageUrl: msg.imageUrl,
   ciphertext: msg.ciphertext,
   idx: msg.idx,
   delta: msg.delta,
   bits: msg.bits,
   secretKey: sk

  })

  console.log("Decode response:", result)

  setDecoded(prev=>({
   ...prev,
   [msg._id]: result.message
  }))

  toast.success("Message decoded")

 }catch(err){

  console.error(err)
  toast.error("Decoding failed")

 }

 setLoading(null)

}


return(

<div className="max-w-5xl mx-auto text-white mt-10">

<h2 className="text-3xl font-bold mb-6">
Secure Mail Inbox
</h2>


{messages.length===0 && (
<p>No messages</p>
)}


{messages.map(msg=>(

<div key={msg._id} className="bg-gray-800 p-4 rounded mb-6">

<p className="mb-2 text-gray-400">
From: {msg.senderEmail}
</p>


<img
src={msg.imageUrl}
className="rounded mb-4"
/>


<button
onClick={()=>handleDecode(msg)}
disabled={loading===msg._id}
className={`px-4 py-2 rounded ${
loading===msg._id
? "bg-gray-600"
: "bg-purple-600 hover:bg-purple-700"
}`}
>

{loading===msg._id
? "Decoding..."
: "Decode Message"}

</button>


{decoded[msg._id] && (

<div className="mt-4 bg-black p-3 rounded">

<p className="text-green-400">
{decoded[msg._id]}
</p>

</div>

)}

</div>

))}

</div>

)

}