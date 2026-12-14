import { defineConfig } from "vitepress";

const base = process.env.BASE || "/";

export default defineConfig({
  title: "CNC Drawing Machine",
  description:
    "A complete build guide: components, assembly, wiring, firmware and software.",
  lang: "en",
  base,

  // Ignore STL download links during dead-link validation.
  ignoreDeadLinks: [/^\/stl\/.*\.stl$/i],

  cleanUrls: true,
  lastUpdated: true,

  head: [["link", { rel: "icon", href: `${base}favicon.svg` }]],

  themeConfig: {
    logo: {
      src: "https://lorddsp3.github.io/cnc-draw-documentation/favicon.svg",
      width: 22,
      height: 22,
    },
    siteTitle: "CNC Drawing Machine",

    nav: [
      { text: "Guide", link: "/guide/introduction", activeMatch: "/guide/" },
      { text: "Components", link: "/guide/components" },
      { text: "Troubleshooting", link: "/guide/troubleshooting" },
    ],

    sidebar: {
      "/guide/": [
        {
          text: "Start here",
          items: [
            { text: "Introduction", link: "/guide/introduction" },
            { text: "Components", link: "/guide/components" },
            { text: "Tools & materials", link: "/guide/tools" },
          ],
        },
        {
          text: "Build",
          items: [
            { text: "Mechanical assembly", link: "/guide/assembly" },
            { text: "Wiring & electronics", link: "/guide/wiring" },
          ],
        },
        {
          text: "Software",
          items: [
            { text: "Firmware", link: "/guide/firmware" },
            { text: "Software & extensions", link: "/guide/software" },
          ],
        },
        {
          text: "Run",
          items: [
            { text: "Calibration", link: "/guide/calibration" },
            { text: "Your first drawing", link: "/guide/first-drawing" },
            { text: "Troubleshooting", link: "/guide/troubleshooting" },
          ],
        },
        {
          text: "Appendix",
          items: [{ text: "G-code reference", link: "/guide/gcode-reference" }],
        },
      ],
    },

    socialLinks: [
      {
        icon: "github",
        link: "https://github.com/lorddsp3/cnc-draw-documentation",
      },
    ],

    search: { provider: "local" },
    outline: { level: [2, 3], label: "On this page" },

    editLink: {
      pattern:
        "https://github.com/lorddsp3/cnc-draw-documentation/edit/main/:path",
      text: "Edit this page",
    },

    footer: {
      message: "Project documentation",
      copyright: "Divyansh Singh Patel © 2026",
    },
  },
});
