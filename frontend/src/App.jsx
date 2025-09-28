import React, { useState } from 'react'
import Upload from './components/Upload'
import Chat from './components/Chat'

function App() {
  const [sheets, setSheets] = useState([])

  return (
    <div className="p-4">
      <h1 className="text-2xl font-bold mb-4">ExcelQuery-Agent</h1>
      <Upload setSheets={setSheets} />
      <Chat />
    </div>
  )
}

export default App
