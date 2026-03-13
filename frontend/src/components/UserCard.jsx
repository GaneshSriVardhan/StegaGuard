export default function UserCard({email,button,label,action}){

return(

<div className="flex items-center justify-between bg-gray-800 px-4 py-2 rounded-lg mb-3">

<div className="flex items-center gap-3">

<div className="w-9 h-9 rounded-full bg-indigo-500 flex items-center justify-center text-sm">
{email[0].toUpperCase()}
</div>

<span>{email}</span>

</div>

{button && (
<button
onClick={action}
className="bg-indigo-600 px-3 py-1 rounded text-sm"
>
{label}
</button>
)}

</div>

)

}