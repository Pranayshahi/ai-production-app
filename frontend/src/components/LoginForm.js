import React, { useState } from 'react';
export default function LoginForm({ onToken }){
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const login = async () => {
    const form = new URLSearchParams();
    form.append('username', email);
    form.append('password', password);
    const res = await fetch((process.env.REACT_APP_API_URL || 'http://localhost:8001') + '/auth/token', {
      method: 'POST',
      headers: {'Content-Type':'application/x-www-form-urlencoded'},
      body: form.toString()
    });
    const data = await res.json();
    if(data.access_token) onToken(data.access_token);
    else alert('Login failed');
  };
  return (
    <div className="max-w-md mx-auto mt-20 p-6 bg-white rounded shadow">
      <h2 className="text-xl font-bold mb-4">Login</h2>
      <input className="w-full p-2 border mb-2" placeholder="Email" value={email} onChange={e=>setEmail(e.target.value)} />
      <input type="password" className="w-full p-2 border mb-2" placeholder="Password" value={password} onChange={e=>setPassword(e.target.value)} />
      <button className="w-full py-2 bg-blue-600 text-white rounded" onClick={login}>Login</button>
    </div>
  );
}
