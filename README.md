# The Chrome Theme of Aaargh

*A Chrome theme, very nearly entirely about* Monty Python and the Holy Grail.

![The theme's artwork in the window, without Chrome's own buttons and tabs](art/mockups/1728x998.jpeg)

> [!IMPORTANT]
> **I have no rights to any of this.** Not the film, not the characters, not the artwork, not the llamas. I made this theme for my own browser, for fun and for no money. It is not official, and nobody connected with Monty Python has approved it or, as far as I know, noticed it. [The slightly more serious version](#who-owns-all-this-not-me) is below.

## What is the airspeed velocity of this theme?

Zero. It is a set of pictures. It has no scripts, asks for no permissions and wants nothing from you, not even a shrubbery. What you get:

- **The Black Beast of Aaargh**, living in a cave under your vertical tabs, judging how many you have open
- **The Holy Grail**, in the top-right corner of the toolbar. You can call off the quest
- **A new tab page** with a castle, a sun with legs, a giant foot, Arthur and Patsy, some knights, a Black Knight who still has all his limbs, and a rabbit you should not pet
- **Llamas** in the credits. Those responsible have been sacked

## Before you set off

- Google Chrome on a computer. Coconuts are optional.
- Vertical tabs, if you want to see the beast. With tabs along the top he stays in his cave.

## Installing it

1. Pick the folder in `themes/` that matches your maximized Chrome window. There is one, for 1728x998 (a 16-inch MacBook Pro). Any other size, [build it](#other-window-sizes).
2. Open `chrome://extensions` and turn on **Developer mode**.
3. Click **Load unpacked** and select that folder.

Keep the folder where it is, because Chrome loads the theme from there.

### Other window sizes

Chrome pins theme images to the top-left corner of the window and will not discuss it. So each version is drawn for one window size. In a smaller window the Grail and the beast get cut off, and the beast does not say it's only a flesh wound.

1. Maximize Chrome, open the developer tools console on any page and run `outerWidth + "x" + outerHeight`.
2. Build that size with [uv](https://docs.astral.sh/uv/), from the repository folder:

```bash
uv run tools/build.py 1920x1000
```

The result goes into `themes/1920x1000`. In short windows some llamas are left out of the credits. They have been told.

### Run away!

To uninstall, open `chrome://settings/appearance` and reset the theme to default.

## What is in the cave

```
├── themes/1728x998/      ready to load
├── theme/manifest.json   theme colours and image names, copied into every version
├── tools/build.py        joins the artwork into themes/<width>x<height>
└── art/
    ├── parts/            every image the build joins
    ├── fonts/            Liberation Sans, for the credits in the sidebar
    └── mockups/          written by the build: the artwork as it sits in the window
```

To change something, edit `art/parts/` or the positions at the top of `tools/build.py`, build again, then load the folder again with **Load unpacked**.

## Why "Aaargh"?

It is what the last words of Joseph of Arimathea say, carved in the Cave of Caerbannog. He must have died while theming it.

## Who owns all this? Not me

Now for something completely serious.

- *Monty Python and the Holy Grail*, its characters, images, names and jokes belong to their owners. I am not one of them, and I claim no rights to any of it.
- This is an unofficial fan project for personal use. It is not affiliated with, endorsed by or sponsored by Monty Python or anyone who holds those rights.
- I can't give you permission to use that material, because it was never mine to give. Please don't sell it or pass it off as official.
- **If you hold the rights and want something removed**, [open an issue](https://github.com/rafalohmann/the-chrome-theme-of-aaargh/issues) and I will take it down. No duel at the bridge required.

The [MIT License](LICENSE) covers only what I wrote: the build script, the manifest and this README. It does **not** cover the images in `art/` and `themes/`. The Liberation Sans fonts in `art/fonts/` have their own [SIL Open Font License](art/fonts/LICENSE).

If you like the theme, go and watch the film. It is much better, and it has sound.
