// pi extension: execute_code — persistent python sandbox (Pangolin pattern).
// Pickle-serializable variables survive between calls (pandas DataFrames included).
// State file per cell via S4_STATE_FILE env; python interpreter via S4_PYTHON.
// Loaded explicitly by s4_agent.py with `pi -e pi_ext/execute_code.ts`.
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { Type } from "typebox";
import { execFileSync } from "node:child_process";
import * as fs from "node:fs";
import * as os from "node:os";
import * as path from "node:path";

const RUNNER = `
import pickle, sys, io, contextlib, pathlib, traceback
state_p, code_p = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
ns = pickle.load(open(state_p, 'rb')) if state_p.exists() else {}
buf = io.StringIO()
try:
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        exec(compile(code_p.read_text(), 'agent_code', 'exec'), ns)
except Exception:
    buf.write(traceback.format_exc())
keep = {}
for k, v in ns.items():
    if k.startswith('__'):
        continue
    try:
        pickle.dumps(v)
        keep[k] = v
    except Exception:
        pass
pickle.dump(keep, open(state_p, 'wb'))
sys.stdout.write(buf.getvalue())
`;

export default function (pi: ExtensionAPI) {
  pi.registerTool({
    name: "execute_code",
    label: "Execute Code",
    description:
      "Execute python in a persistent sandbox. Pickle-serializable variables " +
      "(including pandas DataFrames) survive between calls — define helpers once, " +
      "reuse them in later calls. stdout + tracebacks are returned, truncated at " +
      "20k chars. cwd = the working directory.",
    parameters: Type.Object({
      code: Type.String({ description: "python source to execute" }),
    }),
    async execute(_toolCallId, params, _signal, _onUpdate, _ctx) {
      const state =
        process.env.S4_STATE_FILE ||
        path.join(os.tmpdir(), "pi-execute-code-state.pkl");
      const py = process.env.S4_PYTHON || "python3";
      const codeFile = state + ".last.py";
      fs.writeFileSync(codeFile, params.code);
      let out = "";
      try {
        out = execFileSync(py, ["-c", RUNNER, state, codeFile], {
          encoding: "utf8",
          timeout: 240_000,
          maxBuffer: 16 * 1024 * 1024,
          cwd: process.cwd(),
        });
      } catch (e: any) {
        out =
          (e.stdout?.toString?.() || "") +
          (e.stderr?.toString?.() || "") +
          (e.killed ? "\nTIMEOUT after 240s" : "");
        if (!out) out = String(e.message || e);
      }
      if (out.length > 20_000) {
        out = out.slice(0, 20_000) + `\n...[truncated, ${out.length} chars total]`;
      }
      return { content: [{ type: "text", text: out || "(no output)" }], details: {} };
    },
  });
}
