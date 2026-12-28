#[test]
fn synergies_need_every_profession() {
    for (i,syn) in tree().syn.iter().enumerate(){
        let mut learned=vec![];
        for p in [Some(syn.a),Some(syn.b),syn.c].into_iter().flatten(){
            learned.extend(tree().skills.iter().enumerate().filter(|(_,n)|n.prof==Some(p)).take(syn.need as usize).map(|(i,_)|i as u16));
        }
        assert!(has_syn(syn_mask(&learned),i));
        for j in 0..learned.len(){
            let mut short=learned.clone();
            short.remove(j);
            assert!(!has_syn(syn_mask(&short),i));
        }
    }
}
#[test]
fn progression_boundaries() {
    let c=Cfg{prof_max:40,prof_first:10.,prof_last:300.};
    let mut total=0.;
    for n in 0..40 {
        total+=c.prof_cost(n);
        assert_eq!(c.earned(total-0.01).0,n);
        assert_eq!(c.earned(total).0,n+1);
    }
    assert_eq!(total,6200.);
    assert_eq!(c.earned(1e8).0,40);
}
#[test]
fn hunter_distance_cap() {
    let s=Snap{per_block:0.05,..Snap::default()};
    for (blocks,scale) in [(0.,1.),(12.,1.6),(20.,2.),(48000.,2.),(f64::NAN,1.)] {
        assert_eq!(distance_multiplier(&s,[0.,0.,blocks]),scale);
    }
}
