// Names of picture posts (client 29 Dec 2026): the post, and one picture in the store. Loaded by both upload timers, so nothing else goes in here.
export const isPics = (reel) => /^showreel-(?:[a-z0-9]+-)?post-\d{1,4}-[a-z0-9-]+$/.test(reel || ''), PIC_FILE = /^[0-9a-f]{20}\.jpg$/;
