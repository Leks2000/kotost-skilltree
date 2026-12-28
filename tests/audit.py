"""Exercise the actual route, cost and specialization functions against the shipped graph."""
from pathlib import Path
import json,sys,subprocess,tempfile
from tempfile import TemporaryDirectory
work=TemporaryDirectory()
tmp=Path(work.name)
here=Path(__file__).resolve().parent
mod=here.parent/'sdk'
source=(mod/'src/kotost_skilltree.rs').read_text('utf8')
tree=json.loads((mod/'src/kst_tree_data.rs').read_text('utf8').split('r###"')[1].split('"###')[0])
prior=json.loads((here.parent/'data/tree.json').read_text('utf8'))
assert len(prior['skills'])==588 and len(tree['skills'])==748
for x,y in zip(prior['skills'],tree['skills']):
 assert all(x[k]==y[k] for k in ('id','x','y','d','l','o'))
assert len(tree['profs'])==10 and len(tree['syn'])==13
assert len(set(s['id'] for s in tree['skills']))==748
print('588 old IDs, coordinates and connections unchanged. 748 distinct IDs, 10 professions, 13 synergies.',flush=True)
def part(a,b):return source[source.index(a):source.index(b,source.index(a)+len(a))]
s=tree['skills']
profs=['alchemist','blacksmith','cook','enchanter','hunter','miner','farmer','fisher','lumberjack','builder']
links=[set() for _ in s]
for i,n in enumerate(s):
    for j in n['d']+n['l']+n['o']:
        links[j].add(i)
        if j in n['d']+n['l']:links[i].add(j)
lines=[]
for i,n in enumerate(s):
    lines.append('|'.join([n['id'],str(profs.index(n['id'].split('_')[0])),str(n['st']),','.join(str(x) for x in sorted(links[i]))]))
(tmp/'graph.txt').write_text('\n'.join(lines),'utf8')
rs=part('    const PROFS:', '    const PROF_RU:')+part('    fn prof_index(', '    #[derive')+part('    fn reachable(', '    /// The main professions:')+part('    fn points_left(', '    /// Whether one more')+'''
use std::collections::HashMap;
#[derive(Default)] struct Tree { skills:Vec<Skill>,from:Vec<Vec<u16>> }
struct Skill {id:String,start:bool,prof:Option<usize>}
struct PlayerData {learned:Vec<u16>,mastery:Mastery}
fn tree()->&'static Tree {
    static T:std::sync::OnceLock<Tree>=std::sync::OnceLock::new();
    T.get_or_init(||{
        let mut t=Tree::default();
        for row in include_str!("graph.txt").lines() {
            let f:Vec<_>=row.split('|').collect();
            t.skills.push(Skill{id:f[0].into(),prof:Some(f[1].parse().unwrap()),start:f[2]=="1"});
            t.from.push(f[3].split(',').filter_map(|s|s.parse().ok()).collect());
        } t
    })
}
fn share_of(m:&[bool;NP],p:Option<usize>)->f64 {if m[p.unwrap()] {1.0} else {0.33}}
#[derive(Debug,PartialEq)] enum Kind{Dmg,Dur,DrawSpeed}
#[derive(Debug)] struct Fx{ op:u8,v:f64,kind:Kind }
fn simple_fx(kind:Kind,v:f64)->Fx {Fx{kind,v,op:0}}
#[derive(Default,Debug)]
struct Snap {pot_dur:f64,harm_amp:f64,craft:Vec<(String,Fx)>,food_sat:f64,food_heal:f64,
amplify_all:f64,ench_free:f64,sniper:f64,gem_loot:Vec<(f64,f64)>,xp_ores:f64,
crop_yield:Vec<(f64,f64)>,twins:f64,dfish:f64,treasure:f64,log_yield:Vec<(f64,f64)>,sapling:f64,build_speed:f64}
''' +part('    fn prof_counts(', '    /// The synergies lit') + (here/'checks.rs').read_text('utf8')
rs+='''mod persistence {
use super::*;
use std::sync::{Mutex,MutexGuard};
fn config_dir()->std::path::PathBuf {std::env::temp_dir().join(format!("kotost-skill-audit-{}",std::process::id()))}
struct Server {dirty:bool,players:HashMap<u128,PlayerData>}
struct JStore {dirty:bool}
fn jewel_save(_: &mut JStore) {panic!("unexpected jewelry write")}
fn lock<T>(m:&Mutex<T>)->MutexGuard<'_,T>{m.lock().unwrap()}
static SERVER:Mutex<Option<Server>>=Mutex::new(None);
static JSTORE:Mutex<Option<JStore>>=Mutex::new(None);
#[derive(Default)]
''' + part('    struct PlayerData {', "    /// A player's points left") + part('    pub(super) fn flush_progress()', '    /// `Player.totalExperience`') + '''
fn read_players()->HashMap<u128,PlayerData>{
''' + part('        let t = tree();\n        let mut players = HashMap::new();', '        SIDE_SHARE.store') + '''
 players
}
#[test]
fn two_players_fractional_deeds_and_shutdown() {
 std::fs::create_dir(config_dir()).unwrap();
 let mut a=PlayerData::default();
 a.deeds[5]=12.3456789;
 a.mastery.goal=Some(5);
 let mut b=PlayerData::default();
 b.bought=16;
 b.learned.push(3);
 *lock(&SERVER)=Some(Server{players:HashMap::from([(1,a),(2,b)]),dirty:true});
 flush_progress();
 assert!(!lock(&SERVER).as_ref().unwrap().dirty);
 let loaded=read_players();
 assert_eq!(loaded.len(),2);
 assert_eq!(loaded[&1].deeds[5],12.3456789);
 assert_eq!(loaded[&1].mastery.goal,Some(5));
 assert_eq!(loaded[&2].learned,vec![3]);
 assert_eq!(loaded[&2].bought,16);
 assert_eq!(loaded[&2].deeds[5],0.);
 std::fs::remove_file(config_dir().join("kotost_skilltree_players.txt")).unwrap();
 std::fs::remove_dir(config_dir()).unwrap();
}
}'''
assert [row['id'] for row in tree['syn']]==["smelt","feast","elixir","anvil","gather","vein","garden","sea","carpentry","masonry","forge","mystic","grand"]
syn=[]
for i,row in enumerate(tree['syn']):
 c="None" if 'c' not in row else "Some("+str(profs.index(row['c']))+")"
 syn.append("Syn{a:%s,b:%s,c:%s,need:%d}"%(profs.index(row['a']),profs.index(row['b']),c,row['need']))
 assert source.count('S_'+row['id'].upper())>=2,row['id']
rs=rs.replace('struct Tree {','struct Syn {a:usize,b:usize,c:Option<usize>,need:u32} #[derive(Default)] struct Tree {syn:Vec<Syn>,').replace('let mut t=Tree::default();','let mut t=Tree::default(); t.syn=vec!['+','.join(syn)+'];')
rs=rs.replace('let t=Tree{skills:', 'let t=Tree{syn:vec![],skills:')
rs=rs.replace('struct Snap {','struct Snap {position:[f64;3],per_block:f64,')
rs+=part('    fn syn_mask(', '    /// The profession with most')+part('    fn distance_multiplier(', '    // Opt-in regression probe.')
rs+='struct Cfg {prof_max:u32,prof_first:f64,prof_last:f64} impl Cfg {'+part('        fn prof_cost(', '        fn deed(')+'}'
rs+=(here/'balance.rs').read_text('utf8')
(tmp/'audit.rs').write_text(rs,'utf8')
subprocess.run(['rustc','--edition=2024','-Awarnings','--test','audit.rs','-o','audit.exe'],cwd=tmp,check=True)
subprocess.run([tmp/'audit.exe'],cwd=tmp,check=True)

work.cleanup()
