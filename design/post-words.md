# Post words: caption, search phrases, hashtags, Shorts title (all five channels)

Client, 25 Dec 2026: "work out our captions and keywords and hashtags with the right words". First day live: Sat 26 Dec 2026. This is the only page
for wording; it replaces the wording lines in design/webin20sec.md and design/c3-queue.md. Read it when you write the captions.json entry.

## How much this can move
The first 3 seconds of the film decide reach; words help the right people find a reel later. Do not trade film time for caption time: ten minutes a reel.
- Instagram search reads the caption, hashtags, handle, name and bio (about.instagram.com, "Breaking down how Instagram Search works").
- Hashtags sort a post, they do not push it: Mosseri has said so more than once (reported by Social Media Today). 923 reels of 141 accounts: 3 to 5 tags did the
  same as none (Instapect, 2026, a vendor study). Five is Instagram's limit since Dec 2025.
- Our own posts: the same five tags went out with web reels that reached 246, 647 and 1,147. The number-wiggle reel reached 109,592, and 6,695 as a trial.
- YouTube search matches the title, description and the video itself (support.google.com/youtube/answer/16090438). Tags play "a minimal role".
  Up to three hashtags show by the title; unrelated ones can get a video removed (answer/6390658).

## The four parts
1. **First line = the thing, in the words people type, still one natural sentence.** Name the object or part ("dropdown menu", "tape measure", "SSD"), then what is
   odd about it. Test: would a stranger know the subject from this line alone, with the video off? One name for a thing people call two things ("popup or modal").
2. **Closing lines stay as they are**: one follow line ("Follow for ...", Shorts turns it into Subscribe) and one question. Web's is word for word
   "Follow for a one-line fix every day." until 5 Jan. Pattern: /mnt/project-files/social-manager/closing-lines/preview.txt.
3. **Six search phrases** (`keywords`), most exact first, each something a person would type. No repeats of one phrase in new order, no code nobody searches.
4. **Five hashtags**: the first three name the subject (Shorts shows these), the rest name the field. No tags of our own (#turnsout, #whyisitlikethat, #techin20sec):
   nobody searches them. Every tag must be true of the reel.
Then a **Shorts title** in templates/studio/shorts.json, `reels.<reel>.title`: the search phrase first, 70 letters or fewer, then " #Shorts". Leave `description`
out and it is made from the caption. Start every title differently: the double-post guard refuses look-alikes.
Title test (client, 27 Dec 2026): five Turns Out Shorts (egg, popcorn, toast, teapot, tape) open with a true fact that sounds odd instead of the search phrase; golf,
can, jeans, table and zip keep theirs. Don't change either set. Read Sat 9 Jan, together with the search share below, split by set.

## Per channel
| | First line | Shorts title | Hashtags, after the subject |
|---|---|---|---|
| web | the fault, with the part's real name | "CSS" or the property + the fault | #css, #webdesign, #frontend, #webdev |
| Tech | the buyer's question | the same question + the answer's angle | #buyingguide, #techtips, #gadgets |
| Turns Out | "Why does / Why is ...?" with the everyday name | the question, plain | #howthingswork, #didyouknow, #science |
| One Last Thing | the story's own line, never a search phrase; then one line "A short animated story about ..." | the hook + "Animated short story" | #animatedshort, #shortstory, #animation, #shortfilm |
| re.toggle | the mood line; then one line that names the object and the real sound | the hook, naming the object ("pause button", "vinyl record"); add "satisfying" only when the title has no search word | #uianimation, #satisfying, #uidesign, #motiondesign |

Find the words: search YouTube for the fault in two or three wordings and read what the most-viewed Shorts and videos call it (Google's suggestions are not
reachable from our cloud machines). YouTube shows how many videos use a tag at youtube.com/hashtag/<tag>.

## Changing a caption later
A changed caption or hashtag cancels the client's approval (search phrases and the Shorts title do not): tell the coordinator first. A web trial's first line also lives in
design/trial-plan.json (`first_line`): change both in one push, or the app cannot recognise the post.

## How we judge it: Sat 9 Jan 2027
Shorts: share of views that come from YouTube search (YouTube Analytics, source YT_SEARCH), reels from 26 Dec against those before. 10% or more of a channel's views =
keep working on titles; under 3% = keep the page, spend no more time on it. Instagram gives no search number, so nothing can be proven there: compare
reach only between reels with a similar 3-second leave share. The follow test (5 Jan) reads reels before and after 26 Dec apart.
