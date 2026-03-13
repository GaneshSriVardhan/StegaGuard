import { useState, useEffect } from "react"
import { useUser } from "@clerk/clerk-react"
import { getFriends } from "../hooks/friendsApi"
import { encodeMessage } from "../hooks/encodeApi"
import generateImages from "../utils/generateImages"
import { toast } from "react-toastify"
import getPrivateKeys from "../utils/getPrivateKey"

export default function Encode(){

const {user} = useUser()

const [message,setMessage] = useState("")
const [friends,setFriends] = useState([])
const [selectedFriend,setSelectedFriend] = useState("")
const [images,setImages] = useState([])
const [selectedImage,setSelectedImage] = useState("")
const [metrics,setMetrics] = useState(null)
const [stegoImage,setStegoImage] = useState(null)
const [heatmap,setHeatmap] = useState(null)
const [loading,setLoading] = useState(false)

const myEmail = user?.primaryEmailAddress?.emailAddress


useEffect(()=>{

 if(!myEmail) return

 getFriends(myEmail).then(data=>{

  const list = data.map(f=>{
   return f.senderEmail === myEmail
   ? f.receiverEmail
   : f.senderEmail
  })

  setFriends(list)

 })

},[myEmail])


const handleGenerate = ()=>{

 const imgs = generateImages()

 setImages(imgs)

}


const handleEmbed = async ()=>{

 if(!message || !selectedFriend || !selectedImage){

  toast.error("Fill all fields")
  return

 }

 setLoading(true)

 try{
const keys = await getPrivateKeys(myEmail)

const sk = keys.dilithiumPrivateKey
 const result = await encodeMessage({
  senderEmail: myEmail,
  receiverEmail: selectedFriend,
  message,
  imageUrl: selectedImage,
  secretKey: sk
 })

 setMetrics(result)
 setStegoImage(result.imageUrl)
 setHeatmap(result.heatmap)

 toast.success(result.message)

 }catch(err){

 toast.error("Embedding failed")

 }

 setLoading(false)

}


return(

<div className="max-w-4xl mx-auto text-white mt-10">

<h2 className="text-3xl font-bold mb-6">
Encode Secret Message
</h2>


<textarea
className="w-full text-black p-3 rounded mb-4"
rows="5"
placeholder="Enter secret message"
value={message}
onChange={(e)=>setMessage(e.target.value)}
/>


<select
className="w-full text-black p-2 rounded mb-4"
value={selectedFriend}
onChange={(e)=>setSelectedFriend(e.target.value)}
>

<option value="">Select Friend</option>

{friends.map(f=>(
<option key={f} value={f}>{f}</option>
))}

</select>


<button
onClick={handleGenerate}
className="bg-indigo-600 px-4 py-2 rounded mb-6"
>
Generate Natural Images
</button>


<div className="grid grid-cols-3 gap-4">

{images.map(img=>(

<img
key={img}
src={img}
className={`cursor-pointer border-4 rounded ${
selectedImage===img ? "border-green-500":"border-transparent"
}`}
onClick={()=>setSelectedImage(img)}
/>

))}

</div>


<button
onClick={handleEmbed}
disabled={loading}
className={`px-6 py-3 rounded mt-6 ${
loading
? "bg-gray-600"
: "bg-green-600 hover:bg-green-700"
}`}
>

{loading ? "Generating Stego Image..." : "Embed Message"}

</button>


{/* Loading Spinner */}

{loading && (

<div className="flex flex-col items-center mt-6">

<div className="w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full animate-spin"></div>

<p className="mt-3 text-gray-300">
Embedding message using INN steganography...
</p>

</div>

)}


{/* Stego Image */}

{stegoImage && (

<div className="mt-6">

<h3 className="text-xl mb-3">Generated Stego Image</h3>

<img
src={stegoImage}
alt="stego"
className="rounded-lg border border-gray-600"
/>

</div>

)}


{/* Heatmap */}

{heatmap && (

<div className="mt-6">

<h3 className="text-xl mb-3">Difference Heatmap</h3>

<img
src={heatmap}
alt="heatmap"
className="rounded-lg border border-red-600"
/>

</div>

)}


{/* Metrics */}

{metrics && (

<div className="mt-6 bg-gray-800 p-4 rounded">

<h3 className="text-lg mb-2">Embedding Metrics</h3>

<p>PSNR: {metrics.psnr?.toFixed(2)}</p>

<p>SSIM: {metrics.ssim?.toFixed(4)}</p>

<p>KL Divergence: {metrics.kl?.toFixed(4)}</p>

<p>BER: {metrics.ber?.toFixed(6)}</p>

<p>Payload Capacity: {metrics.capacity} bits</p>

<p>Histogram Similarity: {metrics.hist_similarity?.toFixed(4)}</p>

</div>

)}

</div>

)

}