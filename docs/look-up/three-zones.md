---
kind: look-up
says: "Each part of the platform: what the demo has, what it would be over three zones, and what happens when one of them is gone."
owner: platform
look-again: 2027-03-25
needs: [zones]
---

# Three zones, part by part

This is for whoever builds it. The reasons, and two drawings, stand in [High availability over three zones](../understand/high-availability.md). The settings are those of December 2026: k3s 1.35, Cilium 1.19, kgateway 2.3, CloudNativePG 1.31 with PostgreSQL 18, NATS 2.15, SeaweedFS 4.59 and OpenBao 2.7.

## Each part

From outside to inside:

| Part | In the demo | Over three zones | When one is gone |
|---|---|---|---|
| **Front door** | none | at a firm that runs it in many places. Another firm looks after our web addresses | leaves out the zone that does not say yes, but never more than one. If two say no, it sends calls to all three, because then the question is probably wrong |
| **Zone door** (HAProxy) | one, [the outer door](https://github.com/pavedroads/platform-clusters#what-is-where) | one in each zone. It opens only for the front door and for our check from outside, and has a certificate of ours. It says "well" when its zone finds a second server of Kubernetes that agrees | the other two take its calls |
| **Inner door and gateways** (HAProxy, kgateway), on the way to every app | one door, and a gateway on each computer if there is room | at least one of each in every zone, as a must. They keep a call in its zone: `externalTrafficPolicy: Local` on the gateway, `trafficDistribution: PreferSameZone` on the Service of each app | the others take their calls |
| **Payment page** | waits for an answer as long as it takes | hangs up after ten seconds | asks again with the same key, so nobody pays twice |
| **Clusters** (k3s) | one server of Kubernetes for each, all on one computer | three servers for each, one in each zone. Each computer says in which zone it stands | two still agree, so Kubernetes goes on |
| **Network between computers** (Cilium) | inside one computer | [k3s wants its servers close together, and at private addresses](https://docs.k3s.io/networking/distributed-multicloud). Its maker advises [three zones of one region](https://ranchermanager.docs.rancher.com/how-to-guides/new-user-guides/kubernetes-clusters-in-rancher-setup/checklist-for-production-ready-clusters/recommended-cluster-architecture). A call between two of ours and back takes one or two thousandths of a second. Nothing changes an address on the way, and each zone and cluster has a range of its own. Cilium runs in every cluster | the other two keep their line |
| **Apps** | two copies, on the two machines of production if there is room | three, at least one in each living zone as a must: `topologyKey: topology.kubernetes.io/zone`, `whenUnsatisfiable: DoNotSchedule`, `nodeTaintsPolicy: Honor`, `matchLabelKeys: [pod-template-hash]` | the others serve, and new copies come after about six minutes. When the zone is back, [the Descheduler](https://github.com/kubernetes-sigs/descheduler) spreads them again |
| **Jobs**, such as the payout file at night | a run that breaks off is not started again | it starts once more when its computer dies: `backoffLimit: 1`. Staging runs each job twice already | starts again in another zone after about six minutes. The next run waits until somebody marks the dead computer with [`node.kubernetes.io/out-of-service`](https://v1-35.docs.kubernetes.io/docs/concepts/cluster-administration/node-shutdown/) |
| **Way out** to the card processor and the bank | one copy, which also plays these two. The way to a real one is not built | one in each zone and one in the other region, each with an address that they let in | the others go on |
| **Databases** (PostgreSQL, CloudNativePG) | one server | one writes and two follow, each in a zone of its own as a must: `podAntiAffinityType: required`, `topologyKey: topology.kubernetes.io/zone`. A payment waits for one follower: `synchronous: {method: any, number: 1}`, with `failoverQuorum: true` | a follower that has every confirmed payment takes over |
| **What a lost follower missed** | there is none | the database that writes keeps it, up to a limit: `max_slot_wal_keep_size` | without a limit its disk fills up, and payments stop |
| **Database code** in every app | waits for an answer as long as it takes | gives up after ten seconds, and closes the connection. During a release an app needs up to 35 connections: `connectionLimit: 40`, and more `max_connections` | finds the new database. Linux alone holds on to the dead one for 15 minutes or longer |
| **Messages** (NATS) | one server for each topic | three, one in each zone: `num_replicas: 3`. A message counts when two have it on disk: `sync_interval: always` | the other two go on after some seconds |
| **Files** (SeaweedFS) | one server | each file in two zones, and the list of all files in a database | the other copy serves. New files go to the two living zones |
| **Images** (Zot) | one store for all | one in each zone, with all images and their signatures | each zone starts programs from its own |
| **Secrets** (OpenBao) | one server in each cluster | three in each, with the store `raft`. The store of today can't have a second server | the other two go on after some seconds. An app keeps what it has read |
| **What finds an address by its name** (CoreDNS), and the last check before a start (Kyverno) | one to three copies, wherever there is room | one in each zone as a must, and all of them answer | the others answer. Without them no app finds its database, and nothing new starts |
| **What looks after the others**: databases, backups, the gateway | mostly one copy | one in each zone, and one of them acts | another one acts after about 15 seconds. Else nobody would move the databases |
| **Approval** | one machine, with its records in a file. The chip of that machine opens its key | a small cluster that belongs to Security. Its records lie in a database like the others, and each server opens the key with a chip of its own. All doors pass its page on unopened | the other two go on, and can still sign |
| **Platform cluster**: Pave, the sign-in, the portal, figures, log lines | one copy of each | two or three of nearly everything | may be away for six minutes, because one part of OpenRiti runs only once. No payment needs it |
| **Non-production** | on the same computer | staging is built like production, so that we can practise there | may wait |
| **Figures** that decide about a new version | from every computer, or the version waits | from every computer that Kubernetes takes for alive | a new version of an app can still go out |
| **Numbers** of payments and refunds | made by chance | made from the key of whoever asks | after a move to the other region, a second try has the same number |
| **Backups** | on the same disk as everything else | in another region, also of what the clusters themselves remember. The key that opens them does not lie beside them | go on |
| **The other region** | none | a smaller platform of its own. Its databases read from the one that writes, through a door of their own, and from the backups | the three zones go on. But changes that can't leave for the backups pile up on the disk of the database, and no limit helps. So the disk has room for three days, and an alarm rings |
| **The command that locks a zone out** | none | runs from the laptop of whoever is on call, and needs none of our clusters. It tells the front door, and the walls of the other two zones | when one zone is away already, it says no |
| **Alarm** | an issue on GitHub | a check outside the zones asks the front door, and each zone by itself. It calls the phone of whoever is on call | rings, also when no customer notices anything |

## What crosses the wall

The wall between two zones knows only computers and ports, and lets through nothing that is not in this list. The rules for card data ask for such a list, with a reason for each line.

| Between | Port | For |
|---|---|---|
| the servers of one cluster | TCP 2379 and 2380 | what the cluster remembers. Two of three servers have to agree |
| the computers of one cluster | TCP 6443 and 10250 | Kubernetes itself |
| the computers of one cluster | UDP 51871 and 8472 | all calls between programs: to the database that writes, to its followers, to messages, secrets and other apps. Cilium packs and encrypts them |
| the computers of one cluster | TCP 4240, 4244, 9964 and 9965 | Cilium asks whether the others are well, and gives out its figures. Without them no new version of an app goes on |
| the stores of images | TCP 443 | new images |
| the stores of files | TCP 8080, 8888, 9333, 18080, 18888 and 19333 | new files, and where each one lies |

One more call comes in from the other region: its databases read from the one that writes, at TCP 5432, and both sides show a certificate.

The ports are those of [k3s](https://docs.k3s.io/installation/requirements), [Cilium](https://docs.cilium.io/en/v1.19/operations/system_requirements/) and [SeaweedFS](https://github.com/seaweedfs/seaweedfs/wiki/Production-Setup). Which program calls which one can't be seen here, because all of that is inside one sealed tunnel. The computer at its other end checks it, by name.

Calls from one cluster to another do not cross this wall. They go through [the inner door](https://github.com/pavedroads/platform-clusters#what-is-where) of their own zone, as they do today.

## In a cloud, and in buildings of our own

| | In a cloud | In buildings of our own |
|---|---|---|
| **Zones** | you choose three | three buildings, each with its own power and its own ways to the internet |
| **Lines between them** | they are there, and more than one. [AWS encrypts them](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/) | two for each pair, on two different roads, and we encrypt them. The routers notice a cut within a second ([BFD](https://docs.frrouting.org/en/latest/bfd.html)) |
| **A network for each zone** | you have to draw it. At [AWS](https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html), [Azure](https://learn.microsoft.com/en-us/azure/reliability/reliability-virtual-network) and [Google](https://docs.cloud.google.com/vpc/docs/vpc) one network spans all zones until you do | it is there. Its addresses need a plan, so that none exists twice |
| **Front door, files, servers of Kubernetes** | you switch them on | the front door comes from another firm. The rest stands in the first table |

In both, the rest stays yours: room for one less, the walls between the clusters, the practice, and who decides about a region.
