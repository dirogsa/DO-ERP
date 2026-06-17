"use client";

import { FormEvent, useState } from "react";

const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export default function LoginPage() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [message, setMessage] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true);
    setMessage(null);

    try {
      const response = await fetch(`${apiUrl}/auth/login`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username, password }),
      });

      if (!response.ok) {
        const data = await response.json();
        setMessage(data.detail || "Credenciales incorrectas");
      } else {
        const data = await response.json();
        setMessage(`Login exitoso. Token: ${data.access_token.slice(0, 24)}...`);
      }
    } catch (error) {
      setMessage("Error de conexión con el backend");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="min-h-screen px-6 py-12 sm:px-10 lg:px-16">
      <div className="mx-auto w-full max-w-xl rounded-3xl border border-white/10 bg-slate-950/80 p-10 shadow-2xl shadow-slate-950/20 backdrop-blur-md">
        <div className="space-y-8">
          <div className="space-y-3 text-center">
            <p className="text-sm uppercase tracking-[0.3em] text-sky-300/80">Acceso ERP</p>
            <h1 className="text-3xl font-semibold tracking-tight text-white sm:text-4xl">
              Iniciar sesión en DO-ERP
            </h1>
            <p className="mx-auto max-w-xl text-sm leading-6 text-slate-400">
              Usa las credenciales de prueba para validar el flujo: <strong>admin / admin123</strong>.
            </p>
          </div>

          <form onSubmit={handleSubmit} className="space-y-6">
            <div className="space-y-2">
              <label htmlFor="username" className="block text-sm font-medium text-slate-200">
                Usuario
              </label>
              <input
                id="username"
                name="username"
                value={username}
                onChange={(event) => setUsername(event.target.value)}
                required
                className="w-full rounded-2xl border border-slate-700 bg-slate-900 px-4 py-3 text-white outline-none transition focus:border-sky-400 focus:ring-2 focus:ring-sky-500/30"
              />
            </div>

            <div className="space-y-2">
              <label htmlFor="password" className="block text-sm font-medium text-slate-200">
                Contraseña
              </label>
              <input
                id="password"
                name="password"
                type="password"
                value={password}
                onChange={(event) => setPassword(event.target.value)}
                required
                className="w-full rounded-2xl border border-slate-700 bg-slate-900 px-4 py-3 text-white outline-none transition focus:border-sky-400 focus:ring-2 focus:ring-sky-500/30"
              />
            </div>

            <button
              type="submit"
              disabled={loading}
              className="inline-flex w-full items-center justify-center rounded-full bg-sky-500 px-5 py-3 text-sm font-semibold text-white transition hover:bg-sky-400 disabled:cursor-not-allowed disabled:opacity-60"
            >
              {loading ? "Verificando…" : "Iniciar sesión"}
            </button>
          </form>

          {message ? (
            <div className="rounded-3xl border border-slate-700 bg-slate-900/90 px-5 py-4 text-sm text-slate-200">
              {message}
            </div>
          ) : null}

          <p className="text-xs text-slate-500">
            Este formulario es la base para el inicio de sesión ERP. Para producción se recomienda una integración con OAuth2, JWT en cookies y validación de roles.
          </p>
        </div>
      </div>
    </main>
  );
}
