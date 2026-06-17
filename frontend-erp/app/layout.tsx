import type { Metadata } from "next";
import type { ReactNode } from "react";
import "./globals.css";

export const metadata: Metadata = {
  title: "DO-ERP | ERP con Next.js y FastAPI",
  description: "ERP empresarial con login, SEO optimizado y arquitectura escalable.",
  metadataBase: new URL("http://localhost:3000"),
  openGraph: {
    title: "DO-ERP ERP",
    description: "ERP empresarial creado con Next.js, Tailwind y FastAPI.",
    type: "website",
  },
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="es">
      <body>{children}</body>
    </html>
  );
}
