import Link from "next/link";

export default function HomePage() {
  return (
    <main className="min-h-screen px-6 py-12 sm:px-10 lg:px-16">
      <div className="mx-auto max-w-5xl rounded-3xl border border-white/10 bg-slate-950/80 p-10 shadow-2xl shadow-slate-950/20 backdrop-blur-md">
        <div className="space-y-6 text-center">
          <p className="text-sm uppercase tracking-[0.3em] text-sky-300/80">ERP empresarial</p>
          <h1 className="text-4xl font-semibold tracking-tight text-white sm:text-5xl">
            DO-ERP: backend FastAPI + frontend Next.js
          </h1>
          <p className="mx-auto max-w-2xl text-lg leading-8 text-slate-300">
            Esta primera entrega incluye el backend con autenticación y un login profesional en el frontend.
            Configuración SEO para Google y una estructura clara para escalar módulos ERP adicionales.
          </p>
          <div className="flex flex-col items-center justify-center gap-4 sm:flex-row">
            <Link
              href="/login"
              className="rounded-full bg-sky-500 px-6 py-3 text-sm font-semibold text-white transition hover:bg-sky-400"
            >
              Ir a login
            </Link>
            <a
              href="http://localhost:8000/docs"
              target="_blank"
              rel="noreferrer"
              className="rounded-full border border-slate-700 px-6 py-3 text-sm font-semibold text-slate-200 transition hover:bg-slate-800"
            >
              Documentación API
            </a>
          </div>
        </div>
      </div>
    </main>
  );
}
