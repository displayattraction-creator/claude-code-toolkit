# Modern React, OKLCH Semantic Tokens & Component Composition

Implementation standard distilled from `shadcn-ui/ui` (MIT), `mui/material-ui` (MIT), `magicuidesign/magicui` (MIT), `TailAdmin` (MIT), `shadcn-admin` (MIT), `launch-ui` (MIT), `shadcn-dashboard-landing-template` (MIT), and `web-element-repositories` (MIT).

## 1. OKLCH Semantic Token System (`:root`, `.dark`, `@theme inline`)
- Define semantic pairs (`name` / `name-foreground`) in global CSS (`globals.css` / `index.css`) using OKLCH lightness/chroma/hue:
  - Surfaces & text: `--background` / `--foreground`, `--card` / `--card-foreground`, `--surface` / `--surface-foreground`, `--muted` / `--muted-foreground`
  - Actions & states: `--primary` / `--primary-foreground`, `--secondary` / `--secondary-foreground`, `--accent` / `--accent-foreground`, `--destructive` / `--destructive-foreground`
  - Chrome & data: `--border`, `--input`, `--ring`, `--chart-1`..`--chart-5`, `--sidebar-*`
- **No raw palette overrides:** Use `bg-primary`, `text-muted-foreground`, `text-destructive`, or `<Badge>` variants instead of `bg-blue-500`, `text-gray-600`, or manual `dark:` overrides on individual components.
- **Tailwind layout discipline:**
  - Reserve `className` on primitives for layout (`max-w-md`, `mx-auto`, `mt-4`), not overriding component colors or typography.
  - Use `flex flex-col gap-*` / `flex gap-*` instead of `space-y-*` / `space-x-*`.
  - Use `size-*` when width and height match (`size-10`), `truncate` shorthand, `cn()` for conditional classes, and never override overlay `z-index` manually on `Dialog`/`Sheet`/`Popover`.

## 2. Accessible Form & Primitive Composition
- **Forms:** Wrap controls in `FieldGroup` + `Field` + `FieldLabel` + `FieldDescription` (never bare `div` + `space-y-*`). Set `data-invalid` on `Field` and `aria-invalid` on the input; use `FieldSet` + `FieldLegend` for checkbox/radio groups; use `InputGroup` + `InputGroupInput`/`InputGroupAddon` for inputs with embedded buttons; use `ToggleGroup` for 2–7 discrete choices.
- **Groups & Overlays:** Keep `SelectItem`, `DropdownMenuItem`, `CommandItem`, `MenubarItem`, and `ContextMenuItem` inside their `*Group` wrapper. Always provide `DialogTitle`, `SheetTitle`, and `DrawerTitle` (`sr-only` if visually hidden). Pair `Avatar` with `AvatarFallback`.
- **Use built-in primitives:** Prefer `Alert`, `Empty`, `Separator`, `Skeleton`, `Spinner`, and `Badge` over hand-rolled `div`/`hr`/`animate-pulse` markup.
- **Icons:** Pass icon components directly (`<SearchIcon data-icon="inline-start" />`) without manual `w-4 h-4` sizing classes inside buttons; use RTL logical utilities (`ms-*`, `me-*`, `ps-*`, `pe-*`, `text-start`/`text-end`) for multi-directional layouts.

## 3. Base UI vs. Radix UI vs. MUI Compatibility
- **Radix UI:** Use `asChild` on triggers (`<DialogTrigger asChild><Button>...</Button></DialogTrigger>`); use `sonner` for toasts.
- **Base UI:** Use `render` (`<DialogTrigger render={<Button />}>...`), add `nativeButton={false}` when rendering non-button links/elements, pass `items` to `Select`, and use the Base UI `toast.add()` API.
- **MUI / Enterprise:** Keep theme overrides centralized via `@mui/system` / `createTheme` tokens rather than scattered inline styles.

## 4. UI Ecosystem & License Hygiene
Query `1,094` deduplicated UI libraries, registries, icons, charts, and templates offline without bloating context:
```bash
python scripts/ui_ecosystem_catalog.py --list-categories
python scripts/ui_ecosystem_catalog.py --category "Component Libraries" --free-only --limit 10
```
- **License caution:** Check every external UI library/registry license before copying code—for example, `React Bits` uses **MIT + Commons Clause v1.0** (non-OSI commercial/redistribution restriction), unlike pure MIT libraries (`shadcn/ui`, `MUI`, `Magic UI`, `Launch UI`, `TailAdmin`, `shadcn-admin`).
