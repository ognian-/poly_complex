import EnvLean.MarkovMemory223
import EnvLean.MobiusMultiplicity223
import EnvLean.ResidualNormalForm223
import EnvLean.IncrementalAuthority223
import EnvLean.Theory223Kernel
import Lean.Util.CollectAxioms

open Lean Elab Command

namespace Theory223Export

def targetModules : Array Name := #[
  `EnvLean.MarkovMemory223,
  `EnvLean.MobiusMultiplicity223,
  `EnvLean.ResidualNormalForm223,
  `EnvLean.IncrementalAuthority223,
  `EnvLean.Theory223Kernel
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
    withOptions (fun options => options |>.setBool `pp.universes true
        |>.setBool `pp.fullNames true |>.setBool `pp.explicit false
        |>.setBool `pp.proofs true |>.setBool `pp.deepTerms true
        |>.set `pp.maxSteps (1000000 : Nat)) do
      return toString (← Meta.ppExpr info.type)

private def owningModule? (env : Environment) (name : Name) : Option Name := do
  let index ← env.getModuleIdxFor? name
  env.header.moduleNames[index]?

def emit : CommandElabM Unit := do
  let env ← getEnv
  printJsonLine <| Json.mkObj [("record", .str "theory223_export_start"),
    ("schema", .str "theory223-declarations-v1"), ("module_count", toJson targetModules.size)]
  let mut declarations : Array (Name × ConstantInfo) := #[]
  for moduleName in targetModules do
    let some moduleIndex := env.getModuleIdx? moduleName
      | throwError "Theory223 exporter cannot find imported module {moduleName}"
    let some moduleData := env.header.moduleData[moduleIndex]?
      | throwError "Theory223 exporter has no module data for {moduleName}"
    for info in moduleData.constants do
      if owningModule? env info.name == some moduleName && !info.name.isInternalDetail then
        declarations := declarations.push (moduleName, info)
  declarations := declarations.qsort fun left right => Name.quickLt left.2.name right.2.name
  for (moduleName, info) in declarations do
    let typeText ← prettyType info
    let axioms ← Lean.collectAxioms info.name
    let axioms := axioms.qsort Name.quickLt
    printJsonLine <| Json.mkObj [("record", .str "declaration"),
      ("name", .str info.name.toString), ("module", .str moduleName.toString),
      ("kind", .str (kindString info)), ("type", .str typeText),
      ("signature", .str s!"{info.name} : {typeText}"), ("axioms", nameArrayJson axioms)]
  printJsonLine <| Json.mkObj [("record", .str "theory223_export_end"),
    ("schema", .str "theory223-declarations-v1"), ("module_count", toJson targetModules.size),
    ("declaration_count", toJson declarations.size)]

end Theory223Export

run_cmd Theory223Export.emit
