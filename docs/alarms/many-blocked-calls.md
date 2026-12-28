---
kind: do
says: One app knocks on many closed doors. A wrong setting, or somebody who looks around.
owner: security
look-again: 2027-03-25
needs: [alarms, more-alarms]
---

# Alarm: many blocked calls

**It says:** "payouts-api was blocked 214 times in five minutes." It rings from thirty on, and each new try of the same call counts.

## Do this first

1. See what it tried to reach:

    <!-- try: run, as chloe-dubois -->
    ```console
    $ pave app logs payouts --env production
    ```

2. **It calls an app that ended a release, or went back, within the last hour. Or that app is paused or stopped:** nobody tries closed doors. The network still uses the addresses of copies that are gone. Go back with neither app. It ends within an hour, or when the paused app runs again.
3. **One name, again and again:** a line is missing, or a setting is wrong. Was there a release today? [Go back a version](../do/go-back-a-version.md), and mend it in the morning.
4. **Many names, or addresses that nobody knows:** somebody may be inside. Do not restart the app, because that would wipe the traces. Call Security. They pause it.

Which apps it calls stands under `calls` in its `app.yaml`.

The doors held. Nothing got out.
