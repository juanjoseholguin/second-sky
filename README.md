# Second Sky

[Play it in the browser](https://second-sky-game.vercel.app)

![Title screen](docs/title.jpg)

An original superhero game with a streak of analog horror. Another city hangs upside down over Cendra, and Channel 9 keeps saying everything is fine. Three heroes have six nights to push it back.

Overcast flies, Latch hooks and glides, Anvil jumps and lands. The game counts the bystanders you hurt, and the neighbours remember. Twelve tapes are hidden around the city. English and Spanish.

**Contains flashing static and violence.**

| | | |
|---|---|---|
| ![](docs/1.jpg) | ![](docs/2.jpg) | ![](docs/3.jpg) |

## Play

`npm install`, then `npm run dev`.

WASD to move or fly, Shift to run, Space to take off, glide or leap, C to land or sneak, click to hit, F for the special move, Q to dodge, 1 2 3 to change hero, E to interact, M for the map. Touch controls on phones.

## How it is made

- three.js and Vite, no engine.
- The characters are sculpted in code (`tools/bake.mjs`): blended volumes turned into meshes, then simplified.
- The city and its upside-down twin are generated in code.
- All sound is made for the game; the music is composed with `tools/musica.py`.

World, characters, names, story and music are original. Textures come from [Poly Haven](https://polyhaven.com) (CC0). Type: Anybody and Overpass (OFL).

By Juan José Holguín. Made with the help of AI tools.
