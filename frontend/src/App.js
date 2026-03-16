import { useState } from 'react';
import Login from './components/Login';

export default function App() {
  const [token, setToken] = useState(null);

  if (!token) return <Login onLogin={setToken} />;

  return (
    <div>
      <h1>Dashboard</h1>
      <p>You're logged in!</p>
      {/* Здесь позже можно добавить графики с метриками или кнопки */}
    </div>
  );
}
