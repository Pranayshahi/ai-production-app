import React, { useState } from 'react';
import ChatBox from './components/ChatBox';
import LoginForm from './components/LoginForm';
export default function App(){
  const [token, setToken] = useState(null);
  return (
    <div className="min-h-screen">
      {!token ? <LoginForm onToken={setToken} /> : <ChatBox token={token} />}
    </div>
  );
}
