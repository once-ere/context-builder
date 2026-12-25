# Local verification handoff

## 01  Local Wolfram startup and recovery

### For Advanced Placement students

**Source**  Two short tests were intended to check that the launcher could start a local calculation. Both stalled. Work through that launcher stopped. The activity record did not confirm termination of the two original processes after interruption requests. A direct run of the installed kernel completed the full tests. The kernel is the application that evaluates the mathematics.

### For first-year graduate students

**Source**  These are the two probes for the 360-second handoff. The first expression tests a direct evaluation. The temporary file in the second contained `Print[1+1];`. Its absolute name is historical. The timeout on the second probe did not return a confirmed exit in the session. The process listing was unavailable. No cause is established.

**Path**  `W=/Applications/WolframScript.app/Contents/MacOS/wolframscript`

**Path**  `K=/Applications/Wolfram.app/Contents/MacOS/WolframKernel`

**Probe**  `$W -local $K -code '1+1'`

**Probe**  `D=/var/folders/vq/g388v0qd5_d5r0nyfqyhj4pr0000gn/T`

**Probe**  `timeout 30 $W -local $K -file $D/tmp.fASQk5tZzr/check.wls`

### How to continue

**Source**  From the project root, activate the local Python environment with `source my-venv/bin/activate`. Run `DIRECT_WOLFRAM_KERNEL=1 make verify`. This selects the same local Wolfram kernel with its script option. The shell compares all six outputs before replacing the run record. No cloud service is used. For any further launcher diagnosis, use a fresh temporary file and a time limit with a forced stop for that probe alone.

### Provenance

**Source**  The script mode returned the expected integer in a separate startup test. The direct kernel then completed symbolic checks and the common arithmetic program. This resolves the calculation dependency. The original launcher problem remains open. A separate Git transport probe could not resolve github.com. Local checks do not confirm a remote update.
