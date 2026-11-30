/* Heat Dip site flags — flip these before you publish a change.
 *
 * All feature toggles live in this one object. Other scripts read
 * window.HEATDIP_CONFIG. Leave hidden sections off until you are ready.
 *
 * storeUrl              Connect IQ store URL for Heat Dip.
 *                       Leave empty until the app is published: the site
 *                       then shows a “Coming soon to Connect IQ Store”
 *                       badge instead of a store button.
 *                       TODO: paste the live listing URL when it exists.
 *
 * unlockUrl             KiezelPay unlock page.
 *                       Live product: https://kzl.io/heat-dip
 *                       (one-time $2.99 after the 14-day in-app trial).
 *
 * proStoreUrl /         Aliases kept so the shared Cold Dip scripts
 * proUnlockUrl          (applyProStore) keep working. They mirror
 *                       storeUrl / unlockUrl.
 *
 * goatcounterCode       GoatCounter site code (only the part before
 *                       .goatcounter.com, e.g. "heatdip"). Empty = no
 *                       counter at all. When set, every page loads
 *                       GoatCounter's cookieless counter and the
 *                       privacy note in the footer switches to the
 *                       sentence that mentions it.
 *                       TODO: create the heatdip.goatcounter.com
 *                       account, then set this to "heatdip" and republish.
 *
 * notifyUrl / notifyKey  Where the "notify me" and club forms send their
 *                        rows (Supabase REST, INSERT only). Empty = forms
 *                        fall back to e-mail (mailto).
 *                        TODO: add a Heat Dip table if you want in-page
 *                        forms; do not reuse the Cold Dip endpoint.
 *
 * showVideo / youtubeId  Video section. Stays hidden if the id is empty.
 * showSupport / supportUrl  “Buy me a coffee” block.
 * showTestimonials      Quotes section. Keep false until there are
 *                       reviews you have permission to show.
 * instinctPending       true → models in the build but not yet in the
 *                       store get a “coming soon” badge, heading “120+”.
 */
window.HEATDIP_CONFIG = {
  instinctPending: false,
  showTestimonials: false,
  showPro: false,
  showVideo: false,
  youtubeId: "",
  showSupport: false,
  supportUrl: "",
  storeUrl: "", /* TODO: Connect IQ listing URL when Heat Dip is published */
  unlockUrl: "https://kzl.io/heat-dip",
  proStoreUrl: "", /* alias of storeUrl — TODO: Connect IQ listing when published */
  proUnlockUrl: "https://kzl.io/heat-dip", /* alias of unlockUrl */
  goatcounterCode: "", /* TODO: set to "heatdip" after creating heatdip.goatcounter.com */
  notifyUrl: "",
  notifyKey: "",
  coldDipStoreUrl: "https://apps.garmin.com/en-US/apps/b386c269-1eec-45a3-be73-6c3a3b51d8b0",
  coldDipSiteUrl: "https://lukaszpszenny.github.io/ColdDip/"
};
