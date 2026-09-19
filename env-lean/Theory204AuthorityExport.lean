import EnvLean.ReflectedClaimManifest
import Lean.Util.CollectAxioms

open Lean Elab Command

namespace Theory204AuthorityExport

private def kindString : ConstantInfo → String
  | .axiomInfo _ => "axiom" | .defnInfo _ => "definition"
  | .thmInfo _ => "theorem" | .opaqueInfo _ => "opaque"
  | .quotInfo _ => "quotient" | .inductInfo _ => "inductive"
  | .ctorInfo _ => "constructor" | .recInfo _ => "recursor"

private def prettyType (info : ConstantInfo) : CommandElabM String :=
  liftTermElabM do
    withOptions (fun opts => opts.setBool `pp.universes true
        |>.setBool `pp.fullNames true |>.set `pp.maxSteps (1000000 : Nat)) do
      return toString (← Meta.ppExpr info.type)

private def emitOne (name : Name) : CommandElabM Unit := do
  let env ← getEnv
  let some info := env.find? name | throwError "missing declaration {name}"
  let typeText ← prettyType info
  let axioms ← Lean.collectAxioms name
  let moduleName := match env.getModuleIdxFor? name with
    | some index => env.header.moduleNames[index]?.getD `unknown
    | none => `unknown
  let value := Json.mkObj [
    ("record", .str "declaration"), ("name", .str name.toString),
    ("module", .str moduleName.toString), ("kind", .str (kindString info)),
    ("type", .str typeText),
    ("axioms", .arr <| axioms.qsort Name.quickLt |>.map fun item => .str item.toString)]
  liftIO <| IO.println value.compress

def emit : CommandElabM Unit := do
  liftIO <| IO.println (Json.mkObj [("record", .str "theory204_authority_start")]).compress
  emitOne `EnvLean.ReflectedClaimManifest.manifest_wire_roundTrip
  emitOne `EnvLean.ReflectedClaimManifest.changed_dependency_invalid
  emitOne `EnvLean.ReflectedClaimManifest.unchanged_dependency_valid
  emitOne `EnvLean.ReflectedClaimManifest.finiteArithmeticHolds
  liftIO <| IO.println (Json.mkObj [
    ("record", .str "theory204_authority_end"), ("declaration_count", toJson 4)]).compress

end Theory204AuthorityExport

run_cmd Theory204AuthorityExport.emit
