# Hardware donations and intake

SCOIFA has a Raspberry Pi 4 with a 256 GB Geonix Gold USB SSD and access
to the founder’s personal NixOS workstation. The public publishing pilot
can run through GitHub Pages. Use the workstation for development and
recovery exercises and treat the Pi as a learning and commissioning node.

## Prioritize offers

Use the equipment already available first. If a measured gap remains,
consider a retired college desktop, then student or alumni donations,
donated office PCs and an institutional request for equipment or space.
Consider purchases once a workload and budget have been approved. Prefer
repairable, complete units with a working power supply, Ethernet and
replaceable storage.

The figures below are initial offer-screening estimates. Compare actual
boot, build and recovery times with the intended workload before committing
to an asset.

| Workload | Starting requirement | Check before taking custody |
| --- | --- | --- |
| Public site and publishing sessions | Browser and internet access on an existing machine. Hosting uses GitHub Pages. | Open the page, publish an update and verify it on a second device. |
| Pi infrastructure learning | Current Pi and SSD, a reliable supply, ventilation and a supported private management link. | Record the installed RAM, check link and storage stability, and rehearse console recovery when commissioning resumes. |
| One local learner VM and rebuilds | x86-64, two CPU cores, 4 GB RAM and 64 GB usable storage as a starting point. Prefer 8 GB RAM for a graphical host and build headroom. | Boot the VM, complete a build and rollback, and check the host stays responsive. |
| Simultaneous VMs and recovery exercises | Start screening at four CPU cores, 8 GB RAM and a 128 GB SSD. Prefer 16 GB RAM if concurrent builds exhaust memory. | Test the expected concurrent workload, usable backup storage and restart after power loss. |

The Pi 4 ships with several RAM options. Confirm the board variant and
power supply before planning around it. The current NixOS lab assigns 1 GiB
RAM to its guest and also needs host memory and space for the build and
temporary boot image. [Pi 4 product brief](https://pip.raspberrypi.com/documents/RP-008344-DS-raspberry-pi-4-product-brief.pdf) ·
[NixOS VM lab](https://github.com/scoifa/infra/blob/HEAD/docs/nixos-lab.md)

Measure wall power under the expected workload, including attached devices,
and calculate monthly kWh as watts × hours per day × days ÷ 1000. A 35 W
desktop used for two hours a day would consume about 2.1 kWh in 30 days.
Apply the local tariff in INR and include spare storage and maintenance
time when comparing offers. Confirm ventilation, secure placement, power,
authorized network availability and a named maintainer before accepting
hardware.

## Record custody

1. Ask the owner about condition, accessories, available documentation
   and authority to transfer the device. For college equipment, wait for
   written release through the college’s asset process. A loan needs a
   named custodian, return date and agreed permitted use.
2. Prefer a device with storage removed or a written record of sanitization.
   Keep equipment with unknown contents powered off and set aside. The
   owner or authorized college staff should approve the media-specific
   method, perform it, and supply verification before reuse. Record the
   date and evidence reference. Obtain explicit authorization before any
   work on physical disks. [NIST media sanitization guidance](https://www.nist.gov/publications/guidelines-media-sanitization-3)
3. Add a private inventory row and review it at each term handover and when
   custody changes. Keep donor details, serial numbers, custody records and
   equipment locations out of public repositories.
4. Once authorized, check condition, console access, storage diagnostics,
   and stability with the intended workload. Record the results, mark the
   asset in service or held for repair, and record when it is returned or
   retired.

Use one row per device. A private spreadsheet or text file is sufficient:

```text
Asset ID | Model and specs | Storage and condition | Accessories | Lender or donor record | Custodian and location | Intake and due dates | Authorization and sanitization record | Workload | Status and next review
```

For a loan, record which storage and accessories must be returned and the
owner’s instructions for any test data created during the loan. Record
custody changes and the return or approved retirement date in the same row.
Use the [retired desktop proposal](retired-desktop-proposal.md) once the
capacity gap is recorded and the founder has approved a request.
