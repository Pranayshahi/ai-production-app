import React, { useState, useRef } from 'react';
export default function ChatBox({ token }){
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const containerRef = useRef();
  const send = async () => {
    if(!input.trim()) return;
    setMessages(m=>[...m, {sender:'user', text: input}]);
    setMessages(m=>[...m, {sender:'ai', text: ''}]);
    const idx = messages.length + 1;
    const res = await fetch((process.env.REACT_APP_API_URL || 'http://localhost:8001') + '/chat', {
      method: 'POST',
      headers: {
        'Content-Type':'application/json',
        'Authorization': 'Bearer ' + token
      },
      body: JSON.stringify({message: input})
    });
    const reader = res.body.getReader();
    const decoder = new TextDecoder();
    let done = false;
    let botText = '';
    while(!done){
      const {value, done: d} = await reader.read();
      done = d;
      if(value){
        botText += decoder.decode(value);
        setMessages(old=>{
          const copy = [...old];
          copy[idx] = {sender:'ai', text: botText};
          return copy;
        });
      }
    }
    setInput('');
    containerRef.current?.scrollIntoView({behavior:'smooth', block:'end'});
  };
  return (
    <div className="max-w-3xl mx-auto p-6">
      <div className="flex justify-between mb-4">
        <h1 className="text-2xl font-bold">AI Chat</h1>
        <button className="px-3 py-1 border rounded" onClick={()=>window.location.reload()}>Logout</button>
      </div>
      <div className="bg-white rounded shadow h-96 p-4 overflow-y-auto">
        {messages.map((m,i)=>(
          <div key={i} className={`my-2 ${m.sender==='ai' ? '' : 'text-right'}`}>
            <div className={`inline-block p-3 rounded ${m.sender==='ai' ? 'bg-gray-700 text-white' : 'bg-blue-500 text-white'}`}>
              {m.text}
            </div>
          </div>
        ))}
        <div ref={containerRef} />
      </div>
      <div className="flex mt-4">
        <input value={input} onChange={e=>setInput(e.target.value)} className="flex-1 p-2 border rounded" />
        <button onClick={send} className="ml-2 px-5 bg-blue-600 text-white rounded">Send</button>
      </div>
    </div>
  );
}
