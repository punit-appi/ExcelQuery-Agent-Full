import React from 'react'

function Upload({ setSheets }) {
  const handleUpload = async (e) => {
    const file = e.target.files[0]
    const formData = new FormData()
    formData.append('file', file)

    const res = await fetch('http://localhost:8000/upload_excel/', {
      method: 'POST',
      body: formData,
    })

    const data = await res.json()
    setSheets(data.sheets)
  }

  return (
    <div className="mb-4">
      <input type="file" onChange={handleUpload} />
    </div>
  )
}

export default Upload
