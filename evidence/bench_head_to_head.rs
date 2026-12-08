use std::time::Instant;

use oprf::{
    matrix_util::generate_fixed_b,
    mobius_oprf::{
        generate_compact_mixer, generate_mobius_constants, init_mobius_oprf_receiver,
        init_mobius_oprf_sender, mobius_prf_clear,
    },
    preprocessing::{init_cdm_oprf_receiver, init_cdm_oprf_sender},
    OPRF::OPRFSetting,
};
use rand::SeedableRng;
use scuttlebutt::{field::F128b, ring::FiniteRing, track_unix_channel_pair, AesRng, Block};

struct BenchMetrics {
    c_off_us: f64,
    c_on_us: f64,
    c_off_bits: f64,
    c_on_bits: f64,
    s_off_us: f64,
    s_on_us: f64,
    s_off_bits: f64,
    s_on_bits: f64,
}

fn bench_baseline(batch_size: usize, b: [[scuttlebutt::field::F3; 256]; 82], bc: Vec<scuttlebutt::field::F3>) -> BenchMetrics {
    let bs = bc.clone();
    let (mut client, mut server) = track_unix_channel_pair();

    let handle = std::thread::spawn(move || {
        let mut rng = AesRng::from_seed(Block::from([1u8; 16]));
        let inputs: Vec<F128b> = (0..batch_size).map(|_| F128b::random(&mut rng)).collect();

        let t0 = Instant::now();
        let mut recv = init_cdm_oprf_receiver(
            &mut client,
            &mut rng,
            batch_size,
            b,
            bc,
            OPRFSetting::RevealOutput,
        );
        let c_off_us = t0.elapsed().as_secs_f64() * 1e6 / batch_size as f64;
        let c_off_bits = 1000.0 * client.kilobits_written() / batch_size as f64;

        let kb_before = client.kilobits_written();
        let t1 = Instant::now();
        let _out = recv.oprf_client(inputs, &mut client, &mut rng);
        let c_on_us = t1.elapsed().as_secs_f64() * 1e6 / batch_size as f64;
        let c_on_bits = 1000.0 * (client.kilobits_written() - kb_before) / batch_size as f64;
        (c_off_us, c_on_us, c_off_bits, c_on_bits)
    });

    let mut rng = AesRng::from_seed(Block::from([2u8; 16]));
    let t0 = Instant::now();
    let mut sender = init_cdm_oprf_sender(
        &mut server,
        &mut rng,
        batch_size,
        b,
        bs,
        OPRFSetting::RevealOutput,
    );
    let s_off_us = t0.elapsed().as_secs_f64() * 1e6 / batch_size as f64;
    let s_off_bits = 1000.0 * server.kilobits_written() / batch_size as f64;

    let kb_before = server.kilobits_written();
    let t1 = Instant::now();
    sender.oprf_server(batch_size, &mut server, &mut rng);
    let s_on_us = t1.elapsed().as_secs_f64() * 1e6 / batch_size as f64;
    let s_on_bits = 1000.0 * (server.kilobits_written() - kb_before) / batch_size as f64;

    let (c_off_us, c_on_us, c_off_bits, c_on_bits) = handle.join().unwrap();
    BenchMetrics {
        c_off_us,
        c_on_us,
        c_off_bits,
        c_on_bits,
        s_off_us,
        s_on_us,
        s_off_bits,
        s_on_bits,
    }
}

fn bench_repaired(
    batch_size: usize,
    b: [[scuttlebutt::field::F3; 256]; 82],
    bc: Vec<scuttlebutt::field::F3>,
    mobius: oprf::mobius_oprf::MobiusConstants,
    mixer: oprf::mobius_oprf::MixerConstants,
) -> BenchMetrics {
    let bs = bc.clone();
    let mobius_s = mobius.clone();
    let mixer_s = mixer.clone();
    let (mut client, mut server) = track_unix_channel_pair();

    let handle = std::thread::spawn(move || {
        let mut rng = AesRng::from_seed(Block::from([1u8; 16]));
        let inputs: Vec<F128b> = (0..batch_size).map(|_| F128b::random(&mut rng)).collect();
        let first_in = inputs[0];

        let t0 = Instant::now();
        let mut recv = init_mobius_oprf_receiver(
            &mut client,
            &mut rng,
            batch_size,
            b,
            bc,
            mobius,
            mixer,
            OPRFSetting::RevealOutput,
        );
        let c_off_us = t0.elapsed().as_secs_f64() * 1e6 / batch_size as f64;
        let c_off_bits = 1000.0 * client.kilobits_written() / batch_size as f64;

        let kb_before = client.kilobits_written();
        let t1 = Instant::now();
        let out = recv.oprf_client(inputs, &mut client, &mut rng);
        let c_on_us = t1.elapsed().as_secs_f64() * 1e6 / batch_size as f64;
        let c_on_bits = 1000.0 * (client.kilobits_written() - kb_before) / batch_size as f64;
        (c_off_us, c_on_us, c_off_bits, c_on_bits, first_in, out)
    });

    let mut rng = AesRng::from_seed(Block::from([2u8; 16]));
    let t0 = Instant::now();
    let mut sender = init_mobius_oprf_sender(
        &mut server,
        &mut rng,
        batch_size,
        b,
        bs,
        mobius_s.clone(),
        mixer_s.clone(),
        OPRFSetting::RevealOutput,
    );
    let s_off_us = t0.elapsed().as_secs_f64() * 1e6 / batch_size as f64;
    let s_off_bits = 1000.0 * server.kilobits_written() / batch_size as f64;

    let key = sender.key;
    let kb_before = server.kilobits_written();
    let t1 = Instant::now();
    sender.oprf_server(batch_size, &mut server, &mut rng);
    let s_on_us = t1.elapsed().as_secs_f64() * 1e6 / batch_size as f64;
    let s_on_bits = 1000.0 * (server.kilobits_written() - kb_before) / batch_size as f64;

    let (c_off_us, c_on_us, c_off_bits, c_on_bits, first_in, out) = handle.join().unwrap();
    let expected = mobius_prf_clear(key, first_in, &mobius_s, &mixer_s, b);
    assert_eq!(&out[0..82], &expected[..], "Clear check failed during benchmark!");

    BenchMetrics {
        c_off_us,
        c_on_us,
        c_off_bits,
        c_on_bits,
        s_off_us,
        s_on_us,
        s_off_bits,
        s_on_bits,
    }
}

fn main() {
    println!("Precomputing public B lookup table, DOOM Mobius constants, and Rank-214 compact mixer...");
    let (b, bc) = generate_fixed_b();
    let mobius = generate_mobius_constants();
    let mixer = generate_compact_mixer();

    // Warm-up run (batch = 1)
    let _ = bench_baseline(1, b, bc.clone());
    let _ = bench_repaired(1, b, bc.clone(), mobius.clone(), mixer.clone());

    println!("\n=== HEAD-TO-HEAD MALICIOUS OPRF BENCHMARKS (amortized per query) ===");
    println!("Batch | Variant   | Preproc (ms) | Online (us) | Preproc Comm (KB) | Online Comm (B) | Total Comm (KB)");
    println!("------+-----------+--------------+-------------+-------------------+-----------------+----------------");

    for &batch_size in &[1usize, 4, 16, 64, 256, 1024] {
        let base = bench_baseline(batch_size, b, bc.clone());
        let rep = bench_repaired(batch_size, b, bc.clone(), mobius.clone(), mixer.clone());

        let base_pre_ms = base.c_off_us.max(base.s_off_us) / 1000.0;
        let rep_pre_ms = rep.c_off_us.max(rep.s_off_us) / 1000.0;

        let base_on_us = base.c_on_us.max(base.s_on_us);
        let rep_on_us = rep.c_on_us.max(rep.s_on_us);

        let base_pre_kb = (base.c_off_bits + base.s_off_bits) / 8000.0;
        let rep_pre_kb = (rep.c_off_bits + rep.s_off_bits) / 8000.0;

        let base_on_bytes = (base.c_on_bits + base.s_on_bits) / 8.0;
        let rep_on_bytes = (rep.c_on_bits + rep.s_on_bits) / 8.0;

        let base_tot_kb = base_pre_kb + base_on_bytes / 1000.0;
        let rep_tot_kb = rep_pre_kb + rep_on_bytes / 1000.0;

        println!(
            "{:5} | OpenMPCC  | {:12.3} | {:11.1} | {:17.2} | {:15.1} | {:14.2}",
            batch_size, base_pre_ms, base_on_us, base_pre_kb, base_on_bytes, base_tot_kb
        );
        println!(
            "{:5} | DOOM      | {:12.3} | {:11.1} | {:17.2} | {:15.1} | {:14.2}",
            batch_size, rep_pre_ms, rep_on_us, rep_pre_kb, rep_on_bytes, rep_tot_kb
        );
        println!(
            "      | Delta (%) | {:+11.1}% | {:+10.1}% | {:+16.1}% | {:+14.1}% | {:+13.1}%",
            100.0 * (rep_pre_ms - base_pre_ms) / base_pre_ms,
            100.0 * (rep_on_us - base_on_us) / base_on_us,
            100.0 * (rep_pre_kb - base_pre_kb) / base_pre_kb,
            100.0 * (rep_on_bytes - base_on_bytes) / base_on_bytes,
            100.0 * (rep_tot_kb - base_tot_kb) / base_tot_kb,
        );
        println!("------+-----------+--------------+-------------+-------------------+-----------------+----------------");
    }
}
