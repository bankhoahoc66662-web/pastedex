// The website on Cloudflare: the files of this repository, plus the admin page and the app's
// activation API, which a second Worker serves (pastedex-api, in the app's code repository).
const HOST = "pastedex.com";
// Addresses the website also answers at; their pages move to HOST.
const MOVED = ["www.pastedex.com", "www.pastedex.workers.dev"];

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const { pathname } = url;
    // Never redirected: installed apps and the GitHub Action use the workers.dev address.
    if (pathname === "/admin" || pathname.startsWith("/admin/") || pathname.startsWith("/v1/")) {
      return env.API.fetch(request);
    }
    if (MOVED.includes(url.hostname) && pathname !== "/appcast.xml") {
      return Response.redirect("https://" + HOST + pathname + url.search, 301);
    }
    return env.ASSETS.fetch(request);
  },
};
