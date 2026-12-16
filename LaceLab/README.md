# Lace Lab

How few crossings can you get with six pairs of eyelets?

Open **index.html** in a browser. Browse routes with the slider, or choose **Draw yours** and follow the highlighted holes. Undo lets you change the end of any route. Save SVG exports the current diagram.

## The counting rule

Start at the top left and finish at the top right. Each segment switches sides. Visit each hole once. With n pairs, each side has n − 1 remaining holes to order independently, giving **((n − 1)!)²** routes. Reflections are not identified. This is a standalone model for exploring crossings, not an OEIS sequence verifier.

Two straight segments cross when their endpoints appear in opposite orders on the two sides. Shared endpoints do not count. Orange dots mark intersections. Three strands meeting at one point contribute three crossing pairs.

## Checks

Run `node test.cjs` with Node 18 or later. The tests enumerate all 15,017 routes for two through six pairs, check uniqueness and coverage, and compare pairwise crossings with inversion counts.

## Hosting

Serve the LaceLab directory as a static site. No dependencies or build step.

After editing inline scripts or styles, update their SHA-256 hashes in the content security policy. The tests check both hashes.
