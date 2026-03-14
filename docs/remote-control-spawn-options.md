# Remote Control Spawn Options — Server Mode

This document describes the spawn options available when running ShinobiLife in server mode with remote control enabled. These options allow server administrators to configure and trigger entity spawning remotely via commands or the server API.

## Enabling Server Mode

Start the server with remote control enabled:

```bash
shinobilife-server --mode server --remote-control enabled --port 8080
```

Or via configuration file (`server-config.json`):

```json
{
  "mode": "server",
  "remoteControl": {
    "enabled": true,
    "port": 8080,
    "authToken": "YOUR_SECRET_TOKEN"
  }
}
```

## Spawn Options

### Player Spawn

Configure where and how players spawn when joining the server.

| Option | Type | Default | Description |
|---|---|---|---|
| `spawnPoint` | `{x, y, z}` | `{0, 0, 0}` | Default world coordinates for player spawn |
| `spawnRadius` | `number` | `5` | Random offset radius around the spawn point |
| `spawnRegion` | `string` | `"default"` | Named region identifier for spawn zone |
| `maxPlayersPerRegion` | `number` | `50` | Maximum concurrent players in a spawn region |
| `respawnDelay` | `number` | `3000` | Delay in milliseconds before respawning after defeat |
| `invincibilityDuration` | `number` | `5000` | Post-spawn invincibility window in milliseconds |

### NPC Spawn

Control NPC spawning behavior remotely.

| Option | Type | Default | Description |
|---|---|---|---|
| `npcType` | `string` | — | NPC type identifier (e.g. `"villager"`, `"enemy"`, `"boss"`) |
| `spawnPoint` | `{x, y, z}` | — | World coordinates for NPC placement |
| `spawnCount` | `number` | `1` | Number of NPCs to spawn |
| `level` | `number` | `1` | NPC level |
| `aiProfile` | `string` | `"default"` | AI behavior profile to assign |
| `despawnAfter` | `number` | `0` | Auto-despawn timer in milliseconds (`0` = never) |
| `patrolPath` | `array` | `[]` | Ordered list of waypoints for NPC patrol routes |
| `lootTable` | `string` | `"default"` | Loot table identifier for drops |

### Item Spawn

Spawn items or collectibles into the world.

| Option | Type | Default | Description |
|---|---|---|---|
| `itemId` | `string` | — | Item identifier from the item registry |
| `spawnPoint` | `{x, y, z}` | — | World coordinates for item placement |
| `quantity` | `number` | `1` | Stack count |
| `despawnAfter` | `number` | `60000` | Auto-despawn timer in milliseconds |
| `pickupRestriction` | `string` | `"any"` | Who can pick up: `"any"`, `"team"`, `"owner"` |

## Remote Control API

All spawn endpoints require the `Authorization` header with a valid auth token.

### POST /api/spawn/player

Trigger a player spawn or respawn.

```json
{
  "playerId": "player_123",
  "spawnPoint": { "x": 100, "y": 0, "z": 50 },
  "spawnRegion": "village_start",
  "invincibilityDuration": 8000
}
```

**Response:**

```json
{
  "status": "ok",
  "entityId": "ent_abc",
  "spawnedAt": { "x": 102, "y": 0, "z": 48 }
}
```

### POST /api/spawn/npc

Spawn one or more NPCs.

```json
{
  "npcType": "boss",
  "spawnPoint": { "x": 500, "y": 10, "z": 300 },
  "spawnCount": 1,
  "level": 25,
  "aiProfile": "aggressive",
  "despawnAfter": 600000,
  "lootTable": "boss_tier_2"
}
```

**Response:**

```json
{
  "status": "ok",
  "entities": [
    {
      "entityId": "ent_xyz",
      "npcType": "boss",
      "spawnedAt": { "x": 500, "y": 10, "z": 300 }
    }
  ]
}
```

### POST /api/spawn/item

Spawn an item into the world.

```json
{
  "itemId": "kunai_legendary",
  "spawnPoint": { "x": 200, "y": 5, "z": 150 },
  "quantity": 3,
  "despawnAfter": 120000,
  "pickupRestriction": "any"
}
```

**Response:**

```json
{
  "status": "ok",
  "entityId": "ent_item_001",
  "spawnedAt": { "x": 200, "y": 5, "z": 150 }
}
```

### DELETE /api/spawn/{entityId}

Despawn an entity by ID.

**Response:**

```json
{
  "status": "ok",
  "entityId": "ent_xyz",
  "despawned": true
}
```

### GET /api/spawn/status

List all remotely spawned entities and their current state.

**Response:**

```json
{
  "entities": [
    {
      "entityId": "ent_abc",
      "type": "player",
      "position": { "x": 110, "y": 0, "z": 55 },
      "alive": true
    },
    {
      "entityId": "ent_xyz",
      "type": "npc",
      "npcType": "boss",
      "position": { "x": 500, "y": 10, "z": 300 },
      "alive": true,
      "health": 8500
    }
  ]
}
```

## Batch Spawning

Spawn multiple entities in a single request using `POST /api/spawn/batch`:

```json
{
  "spawns": [
    {
      "type": "npc",
      "npcType": "enemy",
      "spawnPoint": { "x": 100, "y": 0, "z": 100 },
      "spawnCount": 5,
      "level": 10
    },
    {
      "type": "item",
      "itemId": "health_potion",
      "spawnPoint": { "x": 105, "y": 0, "z": 105 },
      "quantity": 10
    }
  ]
}
```

## Server Console Commands

When remote control is enabled, the following console commands are also available:

```
spawn player <playerId> [x y z] [--region <name>]
spawn npc <npcType> <x y z> [--count <n>] [--level <n>] [--ai <profile>]
spawn item <itemId> <x y z> [--quantity <n>] [--despawn <ms>]
despawn <entityId>
spawn list
spawn clear [--type <player|npc|item>]
```

## Error Codes

| Code | Message | Description |
|---|---|---|
| `SPAWN_REGION_FULL` | Region has reached max capacity | Lower `maxPlayersPerRegion` or use a different region |
| `INVALID_SPAWN_POINT` | Coordinates are out of bounds | Verify coordinates are within the world boundary |
| `UNKNOWN_NPC_TYPE` | NPC type not found in registry | Check `npcType` against the NPC registry |
| `UNKNOWN_ITEM` | Item not found in registry | Check `itemId` against the item registry |
| `AUTH_FAILED` | Invalid or missing auth token | Provide a valid `Authorization` header |
| `REMOTE_CONTROL_DISABLED` | Remote control is not enabled | Start the server with `--remote-control enabled` |
