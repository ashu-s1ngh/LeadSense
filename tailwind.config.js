module.exports = {
  content: ["./frontend/index.html", "./frontend/app.js"],
  theme: {
    extend: {
      fontFamily: {
        sans: ["system-ui", "Segoe UI", "sans-serif"],
        display: ["system-ui", "Segoe UI", "sans-serif"],
      },
      colors: {
        ink: "#17191c",
        canvas: "#eaf3fa",
        mist: "#e5f2fb",
        lavender: "#ebe5f3",
        sage: "#e1f0e5",
        butter: "#f7f1dc",
      },
    },
  },
  plugins: [],
};
