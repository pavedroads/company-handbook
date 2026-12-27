---
kind: understand
says: How we would build this for a real firm. Three zones, each with its own network. One may go down, and people can still pay.
owner: platform
look-again: 2027-03-25
needs: [zones]
---

# High availability over three zones

The demo runs on one computer. When that stops, everything stops, and a firm that moves other people's money can't live with that. This is how we would build the same platform for a real one.

**In short:** everything runs in three zones, each with its own network, and each payment is written down in two of them. When one zone goes down, nobody can pay for one to three minutes. Then it goes on by itself, and no confirmed payment is lost. We pay for half as much again as we need on a normal day, and for room in another region.

It is a design. The times come from the documentation of the programs, or we worked them out from it. Nobody has measured them. Whoever wants to build it finds every part in [Three zones, part by part](../look-up/three-zones.md).

## The idea in four rules

A **zone** is a place that can fail alone. It has its own building, its own power, its own network and its own ways to the internet. The clouds call it an availability zone. Our three stand in one region, less than 100 kilometres apart. A private line joins each zone with both others, so when one line is cut, the calls go round through the third zone.

1. **All three zones work, all the time.** None of them stands by. A spare that nobody uses is the one that fails on the day you need it.
2. **Two of three decide.** A payment counts when two zones have written it down. A zone that is cut off is alone, so it can't confirm anything.
3. **A dead zone needs nobody to press a button.** Whichever one it is, the other two go on by themselves. Whoever is on call is woken all the same, because now nothing more may fail.
4. **Whatever takes over asks nobody outside.** Images, permits and secrets lie in each zone already. So GitHub may be away on the same day.

[![Everybody calls a front door, which stands at another firm. It asks three zones whether they are well, and sends calls to all of them. An outside check asks the front door and each zone too. Each zone has a wall around its own network, and holds a door, a copy of each app, the payments data, messages, images and files, and one server of each cluster: production, platform and approval. So each cluster is one over all three. All zones write into the payments data in zone B, and it sends each payment to zones A and C. A private line joins any two zones, and only what is on a list passes. If one breaks, calls go round. Both partners let in one address for each zone, and one for another region. That region is ours too. Backups go there, and databases follow some seconds behind. A person decides to go on there. The zones still share one region, one front door, one card processor and the same software. A payment counts when two zones have written it down.](../drawings/zones.png){ .wide }](../drawings/zones.png "Open this drawing at full size")

Non-production is a fourth cluster, over the same three zones. The drawing leaves it out.

This does happen. On 20 October 2026 one of Google's three zones in London lost its power, and [it took six hours](https://status.cloud.google.com/incidents/Xs2XTHzAVC9YnafnPyzj) until most of it was back. Some moves to the other two zones failed, because these had no room left. And one service had two of its three copies in the dark zone, so it stopped as well.

## One zone goes down

[![Zone B is gone. The front door leaves it out, and sends half of the calls to zone A and half to zone C. The outside check calls a person. The payments database in zone A writes now, for both, and sends each payment to zone C on the line between these two. The servers for messages, of the platform cluster and of the approval cluster agree between these two zones. New copies of the apps start in both. This happens by itself, and the times come from documentation: after 30 seconds calls go to the other two zones, after 1 to 3 minutes people can pay again, after 6 minutes the apps have new copies. If one more zone goes, payments stop. No confirmed payment is lost, and whoever presses again pays once.](../drawings/zone-lost.png){ .wide }](../drawings/zone-lost.png "Open this drawing at full size")

Three things happen side by side:

- **Calls go elsewhere.** The front door asks each zone every ten seconds whether it is well. After three misses it sends no new call there.
- **Another database writes.** Kubernetes takes a computer for dead when it has said nothing for 50 seconds. About 20 seconds later another database takes over, but only one that has every payment we confirmed. On a bad day this takes three minutes.
- **The apps get new copies.** They start in the two living zones after about six minutes. Until then the copies that are there serve everybody.

Whoever pressed "pay" in that minute may read: "No answer came. Press again: you pay only once." The page sends the same key again, and [payments](https://github.com/pavedroads/product-api-payments) takes one key once.

**Until the zone is back**, each database has two servers left, and needs both to confirm a payment. One more dead computer can stop the payments now, so nobody brings in a new version of a cluster or a database. A repair of an app can still go out. The database that writes keeps what the lost one missed, up to a limit, so that its own disk can't fill up. When the zone comes back, its databases read that and follow again. What is older comes from the backups. The apps spread over all three zones again.

**A zone that is only cut off** lives, and it can't know whether the other two do. So it has to step back by itself. Its door says "well" only when it finds a second server of Kubernetes that agrees. Its own database can't confirm a payment alone, and stops after about 15 seconds. So there are never two that confirm.

**A zone that is sick, and not dead,** is the worst case. It is slow, or it comes and goes, and no program is sure enough to act. So whoever is on call runs the command of our practice: the front door and the other two zones lock it out. Then it is a zone that is cut off, and it steps back by itself.

## What can fail

| What is gone | Nobody can pay for | What is lost | Who acts |
|---|---|---|---|
| **A computer** | one to three minutes, if the payments database wrote there. Else up to one minute | nothing that we confirmed | nobody |
| **A whole zone** | the same | nothing that we confirmed | nobody |
| **One line** between two zones | a moment, until the calls go round | nothing that we confirmed | nobody |
| **A zone that is sick** | until somebody locks it out, and one to three minutes more, if the payments database wrote there. Else some calls fail | nothing that we confirmed | a person |
| **The front door** | until our web addresses lead straight to the zone doors, and these let everybody in. We would aim for 15 minutes | nothing | a person |
| **The card processor** | until it is back. Then payments asks again by itself, and cancels what is older than ten minutes | nothing that we confirmed | nobody |
| **Two zones**, or the whole region | until a person moves us to another region. We would aim for one hour | perhaps the last seconds | a person |
| **Nothing, but we made a mistake**, such as a deleted table | hours, if a payment needs that table. We bring back the moment before the mistake, beside the living database, and fetch what is missing | as a rule nothing that we confirmed | a person |

Other books call the second column RTO and the third one RPO. A critical app promises 99.9%, which leaves 43 minutes in 30 days. A lost zone may cost three of them.

## The walls between the zones

Three zones on one network that trusts itself would be one zone again. So each has a network of its own, with addresses that nobody else uses.

- **Two walls, one behind the other.** The wall between two zones knows only computers. Those of one cluster may reach each other [on a few ports](../look-up/three-zones.md#what-crosses-the-wall), and so may the stores of images and files. Nobody else gets through. Which program may call which one is checked on the computer where it runs, by name and with a pass, as inside one zone.
- **Whatever crosses is encrypted on the line itself,** by the routers of both zones. So nobody has to think of it for each program.
- **These walls hold a fault, and not a thief.** A cluster is one over all three zones, and its servers share all its secrets. So whoever takes over one of them has that cluster everywhere. That is why production, the platform, the approvals and non-production are four clusters, with walls between them.
- **Calls stay in their zone where they can.** Only one database writes, so calls to it cross over. Between two apps a proxy picks the copy, and ours does not look at zones yet. So in the first minute one of three such calls still goes to the dead zone, and fails after two seconds.
- **The address that customers know never moves.** It belongs to the front door, which answers to it in many places at once. A zone door opens only for the front door and for our check, so nobody gets around the protection against floods. The front door reads every call, so we choose its firm as carefully as our bank. Only the approval page passes unopened, so that nobody on the way can say yes in our name.
- **Each zone has its own way out.** The card processor and the bank see one address for each zone and one for the other region, and have to let in all four. Each address calls each partner every few minutes. So one that somebody forgot shows up on a quiet day.

## Room for one less

When one zone is gone, the other two carry everything. So none of them is ever more than two thirds full, and an alarm rings before that. We pay for half as much again as we need on a normal day, and [Amazon does the same](https://builder.aws.com/content/3K9SiqiJ369TGkkGzqPM95BuYWI/static-stability-using-availability-zones). On the day itself it would be too late to ask for more, because everybody else in that cloud asks too.

## When the whole region goes down

This happens too. In March 2026 [AWS lost two of its three zones in the UAE](https://www.theregister.com/2026/03/02/amazon_outages_middle_east/) within a day. So a smaller platform waits in another region, far away. It takes no payments, and has everything ready:

- **backups** that nobody can change or delete for 30 days, not even we
- **a follower of each database** of production, some seconds behind
- **images, secrets and a copy of our Git**, and a way to open the secrets without the first region
- **Pave and OpenRiti**, because only they can make the apps from Git
- **room** for all of production, booked beforehand. This is what costs the most here

A person decides to go on there, and never a program. First they lock the old region out, at the front door and at both partners. It may wake up, and it would not know.

The last seconds may be missing. So a payment gets its number from the customer's key, and the card processor gets that number. Then whoever presses again pays once, even if we lost the first try. The apps send their last messages again. And no money goes out until somebody has compared our books with both partners.

Whoever opens this small platform has everything. So its walls are as high as those of production.

## What it doesn't help against

All three zones run the same software, and what one database deletes, the other two delete too. So a bad version, or a mistake of ours, is in all three at once. Other things help there:

- [A new version gets a tenth of the calls first](how-a-version-takes-over.md), and goes back by itself when it does worse than the old one.
- A cluster gets its own new version one zone after the other, and non-production gets it first.
- From the backups we can bring back any minute of the last 30 days, beside the living database.

## How we would know that it works

A takeover that nobody has tried is a hope. So four times a year we would switch off a zone on purpose: first in staging, then in production, by day and with everybody there. A test customer would pay once a second meanwhile. We would stay on two zones for an hour, and then bring the third one back, because coming back can fail too. Twice a year we would bring back a deleted table, and once a year move to the other region and back.

[We did this with one part of the demo after the other](when-something-is-down.md#what-we-have-seen), and it found what no plan had shown.

In the UK [a payment firm has to say](https://www.fca.org.uk/firms/operational-resilience) how long each important service may be away at most, and show with tests that it stays below that. These rules don't ask for a number of zones, and neither do the rules for card data. But [a place that stands ready to take over](https://www.pcisecuritystandards.org/faqs/1323/) has to follow the latter like production itself.

## What it would take

No team changes its `app.yaml`. It asks for a database, and does not say how many servers that has. Most of the work is ours, in [platform-clusters](https://github.com/pavedroads/platform-clusters) and [platform-archetypes](https://github.com/pavedroads/platform-archetypes). But each team brings out two changes of its own: the new version of the shared build, and the code that speaks with the database. Checkout also changes the numbers of payments and refunds, and ends payments that nobody waits for any more. Merchants changes the payment page.

And before all of this, a real firm waits for [a supported version of OpenRiti](../decisions/13-openriti.md), our engine. The one of today is an early one.

## What else we looked at

- **Two zones.** It looks cheaper, and it is not. Each of them has to carry everything alone, so we would pay for twice what we need. And when the line between them breaks, neither can tell whether the other one is dead. A third one has to decide.
- **A cluster of its own in each zone.** A mistake in one cluster would stay in one zone. But [OpenRiti runs an environment on one cluster](https://openriti.dev/docs/v1.4.0-m.4/platform-engineer-guide/deployment-topology/), and [CloudNativePG](https://cloudnative-pg.io/docs/1.31/architecture/), which looks after our databases, moves the writing only inside one. [Form3](https://www.infoq.com/presentations/form3-multicloud-architecture/), which moves payments for banks, does it over three clouds, and had to write tools of its own.
- **Two regions that both take payments.** Each payment would have to wait for an answer over hundreds of kilometres, or two books could say different things.
- **A small second platform with other software.** The bank Monzo has one in another cloud, for [about one percent](https://monzo.com/blog/tolerating-full-cloud-outages-with-monzo-stand-in) of what the first one costs. It still works when our own software is at fault. We would look at it next.
- **Leave more of it to a cloud.** A real firm often does. Then others look after the front door, the files and the servers of Kubernetes. [What a cloud brings, and what stays yours](../look-up/three-zones.md#in-a-cloud-and-in-buildings-of-our-own) has a table of its own.
