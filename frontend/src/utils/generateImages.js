export default function generateImages(){

 const images=[]

 for(let i=0;i<6;i++){

  const seed = Math.floor(Math.random()*10000)

  images.push(`https://picsum.photos/seed/${seed}/128/128`)

 }

 return images
}