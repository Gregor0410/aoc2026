use std::collections::HashMap;
use std::str::FromStr;
fn main() -> Result<(), Box<dyn std::error::Error>>{
    let mut v: Vec<(u32,u32)> = 
        std::fs::read_to_string("input/1")?
        .split("\n")
        .filter_map(|x| u32::from_str(x).ok())
        .fold(HashMap::new(),|mut acc,x| {
            *acc.entry(x).or_insert(0u32)+=1;
            acc
        })
        .into_iter().collect();
    v.sort_by_key(|&(_,v)| v);
    let res:u32 = v.iter().map(|(k,_)| *k).take(3).product();
    println!("{res}");
    Ok(())
}