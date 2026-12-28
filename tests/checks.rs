#[test]
fn shortest_for_every_target() {
    let t=tree();
    for by in [0,5,11,43] {
        let known:Vec<_>=(0..748).map(|i|by>0 && i%by==0).collect();
        let mut dist:Vec<usize>=(0..748).map(|i|if known[i]{0}else if t.skills[i].start {1}else{9999}).collect();
        loop {
            let mut changed=false;
            for (i,edges) in t.from.iter().enumerate(){
                for &j in edges {
                    if dist[j as usize]+1<dist[i] {dist[i]=dist[j as usize]+1;changed=true}
                }
            }
            if !changed {break}
        }
        for i in 0..748 {
            let r=shortest(t,&known,Some(i as u16));
            assert_eq!(r.steps.len(),dist[i],"target {i}");
            if !known[i] {assert_eq!(r.steps.last(),Some(&i))}
            let mut owned=known.clone();
            for v in r.steps {assert!(reachable(t,&owned,v));owned[v]=true;}
        }
    }
    assert!(shortest(t,&[false;748],Some(NONE)).steps.is_empty());
}
#[test]
fn one_way_and_long_links(){
    let t=Tree{skills:(0..5).map(|i|Skill{id:i.to_string(),start:i==0,prof:None}).collect(),
        from:vec![vec![],vec![0],vec![1],vec![2],vec![3,0]]};
    let r=shortest(&t,&[false,false,false,false,true],Some(2));
    assert_eq!(r.steps,vec![0,1,2]);
    assert_eq!(shortest(&t,&[false,true,false,false,false],Some(3)).steps,vec![2,3]);
}
#[test]
fn choices_and_charges(){
    let mut m=Mastery::default();
    assert!(!m.select(0,0,1,false,true));
    assert!(!m.select(11,0,1,true,true));
    assert!(!m.select(0,0,3,true,true));
    assert!(m.select(0,0,1,true,false));
    assert!(!m.select(0,1,2,true,false));
    assert!(!m.select(0,0,2,true,true));
    assert!(m.select(0,1,2,true,true));
    assert!(!m.select(0,1,2,true,true));
    let mut count=[0;NP];count[0]=10;
    assert_eq!(m.paid[0],1);
    let mut earned=[0;NP];earned[0]=12;
    assert_eq!(points_left(&earned,&m.spent(&count),3).0[0],1);
    assert_eq!(points_left(&[0;NP],&m.spent(&count),12).1,1);
}
#[test]
fn saves_and_wire(){
    let mut a=Mastery::default();a.goal=Some(443);
    a.choice=[1,2,1,2,1,2,1,2,1,2];a.paid[8]=291;
    let mut text=String::new();a.save_words(tree(),&mut text);
    let mut b=Mastery::default();
    for word in text.split_whitespace(){b.read_word(tree(),word);}
    let mut buf=vec![];b.encode(&mut buf);
    let c=Mastery::decode(&buf,748);
    assert_eq!(c.goal,a.goal);assert_eq!(c.choice,a.choice);assert_eq!(c.paid,a.paid);
    assert_eq!(Mastery::decode(&[],748).choice,[0;NP]);
    let mut b=Mastery::default();
    for word in ["spec=hunter,7,9","spec=bad,1,1","goal=unknown","spec=cook,1,-1"] {b.read_word(tree(),word);}
    assert_eq!(b.choice,[0;NP]);assert!(b.goal.is_none());
}
#[test]
fn twenty_distinct_effects_and_side_share(){
    let t=tree();
    let mut signatures=std::collections::HashSet::new();
    for p in 0..NP {
        let mut ids:Vec<_>=(0..748).filter(|&i|t.skills[i].prof==Some(p)).collect();
        ids.sort_by_key(|&i|!t.skills[i].start);
        let learned:Vec<_>=ids.iter().take(10).map(|&i|i as u16).collect();
        assert!(!unlocked(t,&learned[1..],&prof_counts(&learned),p));
        assert!(!unlocked(t,&learned[..9],&prof_counts(&learned[..9]),p));
        assert!(unlocked(t,&learned,&prof_counts(&learned),p));
        for v in 1..=2 {
            let mut d=PlayerData{learned:learned.clone(),mastery:Mastery::default()};
            d.mastery.choice[p]=v;
            for main in [true,false] {
                let mut snap=Snap::default();let mut want=HashMap::new();
                apply_mastery(t,&d,&[main;NP],&mut snap,&mut want);
                let sig=format!("{snap:?} {want:?}");
                assert!(signatures.insert(sig));
                if p==P_HUNTER && v==1 {assert_eq!(snap.sniper,0.25*if main{1.0}else{0.33});}
            }
        }
    }
}
