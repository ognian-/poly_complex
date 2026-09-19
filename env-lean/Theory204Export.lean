import EnvLean.Theory204Kernel
import Lean.Util.CollectAxioms

/-!
# Machine-readable export of the Theory204 Lean kernel

The exporter inventories declarations owned by the seven mathematical source
modules and their integration barrel.  Transitive Mathlib and Theory203
declarations are excluded by Lean's declaration-to-module ownership table.
-/

open Lean Elab Command

namespace Theory204Export

def targetModules : Array Name := #[
  `EnvLean.RootedPathCertificate,
  `EnvLean.AdjoinedQuiverSpine,
  `EnvLean.NativeK7TL6,
  `EnvLean.ReflectedClaimManifest,
  `EnvLean.LaurentCyclicAction,
  `EnvLean.FiniteTLClients,
  `EnvLean.K7TwoCellLift,
  `EnvLean.Theory204Kernel
]

private def kindString : ConstantInfo → String
  | .axiomInfo _ => "axiom"
  | .defnInfo _ => "definition"
  | .thmInfo _ => "theorem"
  | .opaqueInfo _ => "opaque"
  | .quotInfo _ => "quotient"
  | .inductInfo _ => "inductive"
  | .ctorInfo _ => "constructor"
  | .recInfo _ => "recursor"

private def nameArrayJson (names : Array Name) : Json :=
  .arr <| names.map fun name => .str name.toString

private def printJsonLine (value : Json) : CommandElabM Unit :=
  liftIO <| IO.println value.compress

private def prettyType (info : ConstantInfo) : CommandElabM String :=
  liftTermElabM do
    withOptions (fun options =>
        options
          |>.setBool `pp.universes true
          |>.setBool `pp.fullNames true
          |>.setBool `pp.explicit false
          |>.setBool `pp.proofs true
          |>.setBool `pp.deepTerms true
          |>.set `pp.maxSteps (1000000 : Nat)) do
      return toString (← Meta.ppExpr info.type)

private def owningModule? (env : Environment) (name : Name) : Option Name := do
  let index ← env.getModuleIdxFor? name
  env.header.moduleNames[index]?

def emit : CommandElabM Unit := do
  let env ← getEnv
  printJsonLine <| Json.mkObj [
    ("record", .str "theory204_export_start"),
    ("schema", .str "theory204-declarations-v1"),
    ("module_count", toJson targetModules.size)
  ]

  let mut declarations : Array (Name × ConstantInfo) := #[]
  for moduleName in targetModules do
    let some moduleIndex := env.getModuleIdx? moduleName
      | throwError "Theory204 exporter cannot find imported module {moduleName}"
    let some moduleData := env.header.moduleData[moduleIndex]?
      | throwError "Theory204 exporter has no module data for {moduleName}"
    for info in moduleData.constants do
      if owningModule? env info.name == some moduleName && !info.name.isInternalDetail then
        declarations := declarations.push (moduleName, info)

  declarations := declarations.qsort fun left right =>
    Name.quickLt left.2.name right.2.name

  for (moduleName, info) in declarations do
    let typeText ← prettyType info
    let axioms ← Lean.collectAxioms info.name
    let axioms := axioms.qsort Name.quickLt
    printJsonLine <| Json.mkObj [
      ("record", .str "declaration"),
      ("name", .str info.name.toString),
      ("module", .str moduleName.toString),
      ("kind", .str (kindString info)),
      ("type", .str typeText),
      ("signature", .str s!"{info.name} : {typeText}"),
      ("axioms", nameArrayJson axioms)
    ]

  printJsonLine <| Json.mkObj [
    ("record", .str "theory204_export_end"),
    ("schema", .str "theory204-declarations-v1"),
    ("module_count", toJson targetModules.size),
    ("declaration_count", toJson declarations.size)
  ]

end Theory204Export

run_cmd Theory204Export.emit
