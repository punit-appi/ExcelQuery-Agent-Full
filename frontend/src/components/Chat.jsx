import React, { useState } from 'react'

function Chat() {
  const [question, setQuestion] = useState('')
  const [answer, setAnswer] = useState('')
  const [chart, setChart] = useState('')

  const ask = async () => {
    const res = await fetch('http://localhost:8000/ask/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query: question }),
    })
    const data = await res.json()
    setAnswer(data.answer)
    setChart(data.chart)
  }

  return (
    <div>
      <input
        type="text"
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        placeholder="Ask about your data..."
        className="border p-2 mr-2"
      />
      <button onClick={ask} className="bg-blue-500 text-white p-2 rounded">
        Ask
      </button>
      <div className="mt-4">
        <p>{answer}</p>
        {chart && <img src={`data:image/png;base64,${chart}`} alt="chart" />}
      </div>
    </div>
  )
}

export default Chat
