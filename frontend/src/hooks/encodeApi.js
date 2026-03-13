const API = "http://127.0.0.1:8000/api"

export const encodeMessage = async (data) => {

  const res = await fetch(`${API}/encode`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify(data)
  })

  const result = await res.json()

  return result

}