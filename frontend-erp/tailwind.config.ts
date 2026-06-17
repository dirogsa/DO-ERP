import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./app/**/*.{js,ts,jsx,tsx}", "./components/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        primary: {
          950: "#020617",
          900: "#0f172a",
          500: "#4f46e5",
        },
      },
    },
  },
  plugins: [],
};

export default config;
