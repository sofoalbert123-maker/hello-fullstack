'use client';

import { useEffect, useState } from 'react';

export default function Home() {
  const [message, setMessage] = useState<string>('Loading...');
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

    fetch(`${apiUrl}/api/message`)
      .then((res) => res.json())
      .then((data) => setMessage(data.message))
      .catch((err) => setError(err.message));
  }, []);

  return (
    <div className="container">
      <div className="card">
        <h1>Full-Stack Hello World</h1>
        {error ? (
          <p className="error">Error: {error}</p>
        ) : (
          <p className="message">{message}</p>
        )}
        <div className="tech-stack">
          <span>Next.js</span>
          <span>FastAPI</span>
          <span>PostgreSQL</span>
        </div>
      </div>
    </div>
  );
}
