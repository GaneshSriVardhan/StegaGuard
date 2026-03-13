export default function ImageSelector({ images, selectedImage, onSelect }) {

  if (!images || images.length === 0) {
    return (
      <p className="text-gray-400 text-center mt-4">
        Click "Generate Natural Images" to create images
      </p>
    )
  }

  return (

    <div className="grid grid-cols-3 gap-4">

      {images.map((img) => (

        <img
          key={img}
          src={img}
          alt="generated"
          className={`cursor-pointer border-4 rounded transition-all ${
            selectedImage === img
              ? "border-green-500 scale-105"
              : "border-transparent"
          }`}
          onClick={() => onSelect(img)}
        />

      ))}

    </div>

  )

}