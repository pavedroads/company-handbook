---
kind: do
says: Change the drawing at the top of a README, and its picture with it.
owner: platform
look-again: 2027-06-26
needs: []
---

# Change a drawing

Each of our repositories opens with a drawing. It shows at one look what stands there, and who speaks with whom. A drawing that is wrong is worse than none, so it changes in the same pull request as the thing that it shows.

It is two files side by side, in the folder `docs/drawings/`:

| File | What it is |
|---|---|
| `jobs.drawio` | the drawing itself. Change this one |
| `jobs.png` | the picture that the README shows, with a copy of the drawing inside |

## You want to change one

1. Open the file that ends with `.drawio` in [draw.io](https://www.drawio.com). It runs on your computer and in the browser, and nobody has to sign in.
2. Change it. A box is one piece with its icon and its words. An arrow follows its two boxes when you move them.
3. Save it. It stays unpacked, so that others can read your change: no tick at "File", "Properties", "Compressed".
4. Choose "File", "Export as", "PNG". Take a zoom of 200%, and keep the tick at "Include a copy of my diagram". Save it over the old picture.
5. Read what stands for the picture in `README.md`, between the brackets. It is for everybody who can't see it. Is it still right?
6. Send both files in one pull request.

With draw.io on your computer, one line does step 4: `drawio -x -f png -e -s 2 -o jobs.png jobs.drawio`.

## Who looks after it

The check of every pull request compares the picture with the drawing. It also sees when a box leads to a file that is gone. Some drawings promise to show everything on a list, such as each component in `app.yaml`. When the list grows and the drawing does not, the check names what is missing. [What it says, and what to do](https://github.com/pavedroads/platform-workflows/blob/main/docs/check.md#drawings) has each answer.

**Not there yet:** this check counts in a repository once its `ci.yml` calls the next version of the shared build. Until then Platform runs it by hand.

## You want a new one

1. Write down the one sentence that somebody should remember. Do you need two? Then make two drawings.
2. Look which kind of view answers the question of your reader. The table below has an example of each.
3. Copy both files of the example, and change them.
4. Keep to 14 boxes at most, and to few words. A README shows the picture at two thirds of its size.
5. Colour says who answers for a thing. Gold is Platform, purple is Security, green is a product team, blue is OpenRiti. Grey is GitHub and what others made. A dashed edge is outside the firm.
6. One thing has one icon and one name in all our drawings. So copy the box from a drawing that has it.
7. An arrow goes from whoever begins the call to whoever answers. A dashed one is signed or locked, or it waits. An arrow in another colour has its own line in the key.
8. Leave out what gets old by itself: a version, a day, how many there are, the name of a person.

| Your reader asks | The view | An example |
|---|---|---|
| What does the firm do, and what is below it? | enterprise architecture | [the first page of all](https://github.com/pavedroads) |
| Who calls this, and whom does it call? | solution architecture | [payments](https://github.com/pavedroads/product-api-payments) |
| Which programs are in it, and how do they meet? | technical architecture | [Pave](https://github.com/pavedroads/platform-cli) |
| What runs where? | cluster view | [the three clusters](https://github.com/pavedroads/platform-clusters) |
| Which way leads there? | network view | [the doors of the clusters](https://github.com/pavedroads/platform-clusters#what-is-where) |
| What is in here, and who uses it? | logical view | [the contracts](https://github.com/pavedroads/company-specs) |
| Where does this come from? | data flow | [the pages of this handbook](https://github.com/pavedroads/company-handbook#where-each-page-comes-from) |
| What can happen to it? | its states | [a release](https://github.com/pavedroads/platform-cli#how-a-release-moves) |
| May I do this alone? | who may do what | [a yes from Security](https://github.com/pavedroads/team-security) |
| Where do I begin? | where to begin | [the four doors](https://github.com/pavedroads/company-handbook) |
