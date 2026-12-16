# 10.11 In real apps

[⬅️ Previous: 10 Deletes and hidden rows](10-deletes.md) | [📖 Contents](README.md) | [Next ➡️ 12 The market](12-the-market.md)

Status: written

![Title card: in real apps. The same problem in apps you know. Each app picked one way from the tree. Badges: add wins, newest whole list wins, last writer wins.](pictures/11-in-real-apps-0-title.svg)

Every app that keeps a shared list meets our clash. Each app picked one branch of the tree on page 02.
Here are three apps. Each scene is a sketch of the app's screen, with two people, Ana and Ben. First each one makes a move. Then you see what both see.
The badge on each frame names the way the app chose.

## App 1: a shared shopping-list app (made up) <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins">

In this app, each line is one item of our list. Ana and Ben are two people using it offline.
This app is made up. It shows a list app that sends operations and uses add wins.

### 1. Each one's move <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins">

![Ana's app shows milk, newly added. Ben's app shows milk gone. Both apps are offline.](pictures/11-in-real-apps-list-1-two-moves.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's app shows milk, newly added. Ben's app shows milk gone. Both apps are offline.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana taps "+ milk" at 6:00, for a cake: "+ milk Ana#2". Ben taps the trash can on milk at 7:00: "delete milk Ben#2 (names Ana#1)".

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a person acts in the app, then the app writes one card with only that change.

A red dashed row means the item has left that screen.

### 2. Each app decides <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins">

![Each app reads the delete card. It names milk Ana#1. So Ana#1 is removed, and Ana#2 is kept.](pictures/11-in-real-apps-list-2-each-app-decides.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Each app reads the delete card. It names milk Ana#1. So Ana#1 is removed, and Ana#2 is kept.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Removed: milk Ana#1, the milk Ben bought. Kept: "+ milk Ana#2". Ben never saw that card.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a delete card does not name a card, then that card stays.

### 3. What both see <img src="../../assets/badges/deltas--add-wins.svg" height="28" alt="Operations > Add wins">

![Both apps show bread, eggs and milk. Milk stays. It is Ana's new milk, for the cake.](pictures/11-in-real-apps-list-3-what-both-see.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Both apps show bread, eggs and milk. Milk stays. It is Ana's new milk, for the cake.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Both apps hold "+ milk Ana#2" and the grey row for Ana#1.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If the app uses add wins, then nobody's item vanishes by accident.

## App 2: a list app built on Ditto <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

Ditto is a tool that lets apps share data between devices, even offline.
In this app, the whole list is kept as one value, an array. Ana and Ben are two people using it offline.
Ditto's own guide says how it treats an array. "Arrays are simpler but use whole-value LWW — the entire array is treated as one unit" ([Ditto: conflict resolution patterns](https://docs.ditto.live/best-practices/conflict-resolution-patterns), read on the vendor's page). LWW means last writer wins. For one whole value, that is our way 1: the newest whole list wins.
The app itself is made up. The rule is Ditto's.

### 1. Each one's move <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

![Offline, Ana's app shows bread and milk. Ben's app shows bread and eggs.](pictures/11-in-real-apps-ditto-1-two-moves.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Offline, Ana's app shows bread and milk. Ben's app shows bread and eggs.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana adds milk at 6:00. Ben adds eggs at 7:00. Each app saves its whole list, with its time.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If the list is one value, then every edit saves the whole list again.

### 2. The later list wins <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

![Back online, each app sends its whole list. Ben's list, from 7:00, is later. It replaces Ana's list.](pictures/11-in-real-apps-ditto-2-the-later-list-wins.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Back online, each app sends its whole list. Ben's list, from 7:00, is later. It replaces Ana's list.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Two whole lists travel: "bread, milk" at 6:00 and "bread, eggs" at 7:00.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two whole lists meet, then the one with the later time stays and the other is thrown away.

### 3. What both see <img src="../../assets/badges/newest-whole-wins.svg" height="28" alt="Newest whole list wins">

![Both apps show bread and eggs. Ana's milk is lost, with no error and no warning.](pictures/11-in-real-apps-ditto-3-what-both-see.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Both apps show bread and eggs. Ana's milk is lost, with no error and no warning.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Both apps hold Ben's whole list. Ana's list is gone.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a whole list replaces another, then a change that was not on it is lost.

Ditto's guide also says: "whole-value LWW means one writer's changes silently win — there is no error or notification."
For lists that many people edit, it points to maps. "For multi-writer collections, maps give you automatic, fine-grained merge" ([same page](https://docs.ditto.live/best-practices/conflict-resolution-patterns), read on the vendor's page).

## App 3: a music feed, built on SoundCloud's Roshi <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

Roshi is a store for feeds, made at SoundCloud. Its page says: "The originating use case is the SoundCloud stream." It also says Roshi uses "a LWW-element-set CRDT with limited inline garbage collection" ([Roshi on GitHub](https://github.com/soundcloud/roshi), read on the project's own page). That is last writer wins, per item.
In this app, a feed is a list of posts. Each post is one item of our list. Ana and Ben run one band page from two phones.
Roshi keeps the feed in several identical copies, and every edit goes to all of them (same page). The band page and the posts are made up.

### 1. Each one's move <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Ana's app shows Sun and Rain, with Rain newly posted. Ben's app shows Sun, with Rain gone.](pictures/11-in-real-apps-feed-1-two-moves.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Ana's app shows Sun and Rain, with Rain newly posted. Ben's app shows Sun, with Rain gone.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Ana posts the track Rain at 6:00: "+ Rain". Ben sees Rain on his app. He thinks it is an old demo and deletes it at 7:00: "delete Rain". Sun was posted earlier.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If a person posts or deletes, then the card carries the time of the edit. In Roshi a card has a time, not an id like Ana#1.

### 2. Two copies, two orders <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Copy 1 of the feed gets the add, then the delete: Rain goes. Copy 2 gets the delete first and keeps it as a grey row. Then the late add is refused.](pictures/11-in-real-apps-feed-2-two-copies.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Copy 1 of the feed gets the add, then the delete: Rain goes. Copy 2 gets the delete first and keeps it as a grey row. Then the late add is refused.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Roshi keeps a delete with its time. Its page says: "If the existing timestamp is higher than the incoming timestamp, the write is a no-op". A no-op changes nothing.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If two cards touch one post, then the card with the later time decides, in whatever order they arrive.

### 3. What both see <img src="../../assets/badges/deltas--last-writer-wins.svg" height="28" alt="Operations > Last writer wins">

![Both apps show Sun only. Rain is gone, as Ben asked.](pictures/11-in-real-apps-feed-3-what-both-see.svg)

<img src="../../assets/icons/what-you-see.svg" height="22" alt="What you see"> **You see:** Both apps show Sun only. Rain is gone, as Ben asked.

<img src="../../assets/icons/what-phones-send.svg" height="22" alt="What the phones hold and send"> **The phones hold and send:** Both copies keep "delete Rain" at 7:00, as a grey row. Sun stays: nobody touched it.

<img src="../../assets/icons/the-rule.svg" height="22" alt="The rule"> **The rule:** If the later edit is a delete, then the post is gone. To bring it back, Ana must post it again, later.

Three apps, three branches of the tree: add wins, newest whole list wins, last writer wins. The next page lists more products, with their sources.

Next: What does the whole market do?

---

[⬅️ Previous: 10 Deletes and hidden rows](10-deletes.md) | [📖 Contents](README.md) | [Next ➡️ 12 The market](12-the-market.md)
