// The website on Cloudflare: the files of this repository, plus the admin page and the app's
// activation API, which a second Worker serves (pastedex-api, in the app's code repository).
export default {
  async fetch(request, env) {
    const { pathname } = new URL(request.url);
    if (pathname === "/admin" || pathname.startsWith("/admin/") || pathname.startsWith("/v1/")) {
      return env.API.fetch(request);
    }
    return env.ASSETS.fetch(request);
  },
};
