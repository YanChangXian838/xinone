import sys, json
sys.path.insert(0, r'C:\Users\25108\Documents\deepseek-harness\default-workspace')
import ue_mcp_client as c

c.init()
OBJ = 'editor_toolset.toolsets.object.ObjectTools'
BP = 'editor_toolset.toolsets.blueprint.BlueprintTools'
bp = '/Game/DaoRu/Retargeted3/ABP_Unarmed.ABP_Unarmed'
idle = bp + ':AnimGraph.AnimGraphNode_StateMachine_0.Locomotion.AnimStateNode_1.Idle'
sp = idle + '.AnimGraphNode_SequencePlayer_1'


def j(r):
    t = c.text_of(r)
    try:
        return json.loads(t)
    except Exception:
        return t


land = j(c.call('editor_toolset.toolsets.asset.AssetTools', 'find_assets',
                {'folder_path': '/Game/DaoRu/Retargeted3', 'name': 'MM_Land'}))
print('land', land)
vals = {
    'sequence': {'refPath': '/Game/DaoRu/Retargeted3/MM_Land.MM_Land'},
    'playRate': 0.0,
    'startPosition': 0.95,
}
print('set ->', str(j(c.call(OBJ, 'set_properties', {'instance': {'refPath': sp}, 'values': json.dumps(vals)})))[:300])
print('read ->', str(j(c.call(OBJ, 'get_properties', {'instance': {'refPath': sp},
                                                      'properties': ['sequence', 'playRate', 'startPosition']})))[:400])
print('compile ->', str(j(c.call(BP, 'compile_blueprint', {'blueprint': {'refPath': bp}})))[:200])
