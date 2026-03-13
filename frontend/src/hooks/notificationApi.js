const API = "http://127.0.0.1:8000/api"

export async function getNotifications(userId){

 const res = await fetch(`${API}/notifications/${userId}`)

 return res.json()

}