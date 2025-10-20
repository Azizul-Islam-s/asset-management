// // frappe-ready wrapper
// // frappe.provide("asset.dashboard");

// frappe.ready(function() {

//   const today = frappe.datetime.get_today();
//   const from_date = document.querySelector('#from_date');
//   const to_date = document.querySelector('#to_date');
//   const dashboard_div = document.querySelector('#dashboard-data');

//   from_date.value = today;
//   to_date.value = today;
//   console.log(today);

//   async function load_dashboard() {
//     dashboard_div.innerHTML = `<p>⏳ Loading...</p>`;
//     try {
//       const overall_metrics = await frappe.call({
//         method: "asset.www.asset-dashboard.get_asset_total_downtime",
//         // method: "asset.custom_dashboard_script.asset_dashboard.get_asset_total_downtime",
//         args: { from_date: from_date.value, to_date: to_date.value }
//       });

//       const overall_metrics_data = overall_metrics.message || {};

//       const mech_elec = await frappe.call({
//         method: "asset.www.asset-dashboard.mechanic_and_electrician_info",
//         // method: "asset.custom_dashboard_script.asset_dashboard.mechanic_and_electrician_info",
//         // args: { from_date: from_date.value, to_date: to_date.value }
//       });

//       const mechanic_n_electrician_data = mech_elec.message || {};


//       const kpis = await frappe.call({
//         method: "asset.www.asset-dashboard.get_asset_repair_timings",
//         args: { from_date: from_date.value, to_date: to_date.value }
//       });

//       const kpis_data = kpis.message || {};  
      
//       const ticket_analysis = await frappe.call({
//         method: "asset.www.asset-dashboard.get_asset_repair_ticket_summary",
//         args: { from_date: from_date.value, to_date: to_date.value }
//       });
//       const ticket_analysis_data = ticket_analysis.message || {};  
      

//       // // Maintenance Ticket Summary (New Part)
//       // const maintenance = await frappe.call({
//       //   method: "asset.www.asset-dashboard.get_maintenance_ticket_summary",
//       //   args: { from_date: from_date.value, to_date: to_date.value }
//       // });
//       // const maintenance_data = maintenance.message || {};      

//       dashboard_div.innerHTML = `
//         <div class="section">
//           <h3 class="section-title">📊 OVERALL METRICS</h3>
//           <div class="metrics-grid">
//             <div class="metric-card"><h4>DOWNTIME (Hours)</h4><p class="metric-value">${parseFloat(overall_metrics_data.total_downtime).toFixed(2)}</p></div>
//             <div class="metric-card"><h4>MACHINES UNDER DOWNTIME</h4><p class="metric-value">${overall_metrics_data.machines_under_downtime}</p></div>
//             <div class="metric-card"><h4>REPAIRED TICKETS</h4><p class="metric-value">${overall_metrics_data.repaired_tickets}</p></div>
//           </div>
//         </div>

//         <div class="section">
//           <h3 class="section-title">🛠️ MECHANIC'S (Today)</h3>
//           <div class="metrics-grid">
//             <div class="metric-card"><h4>TOTAL ONLINE</h4><p class="metric-value">${mechanic_n_electrician_data.online_mechanic}</p></div>
//             <div class="metric-card warning"><h4>BUSY</h4><p class="metric-value">${mechanic_n_electrician_data.busy_mechanic}</p></div>
//             <div class="metric-card success"><h4>FREE</h4><p class="metric-value">${mechanic_n_electrician_data.online_mechanic - mechanic_n_electrician_data.busy_mechanic}</p></div>
//           </div>
//         </div>

//         <div class="section">
//           <h3 class="section-title">⚡ ELECTRICIAN'S (Today)</h3>
//           <div class="metrics-grid">
//             <div class="metric-card"><h4>TOTAL ONLINE</h4><p class="metric-value">${mechanic_n_electrician_data.online_electrician}</p></div>
//             <div class="metric-card warning"><h4>BUSY</h4><p class="metric-value">${mechanic_n_electrician_data.busy_electrician}</p></div>
//             <div class="metric-card success"><h4>FREE</h4><p class="metric-value">${mechanic_n_electrician_data.online_electrician - mechanic_n_electrician_data.busy_electrician}</p></div>
//           </div>
//         </div>

//         <div class="section">
//           <h3 class="section-title">Ticket KPI's</h3>
//           <div class="metrics-grid">
//             <div class="metric-card"><h4>AVG RESPONSE TIME</h4><p class="metric-value">${kpis_data.avg_response_time}</p></div>
//             <div class="metric-card"><h4>MEAN TIME TO REPAIR</h4><p class="metric-value">${kpis_data.mean_time_to_repair}</p></div>
//             <div class="metric-card"><h4>SUPERVISOR APPROVAL TIME</h4><p class="metric-value">${kpis_data.supervisor_approval_time}</p></div>
//             <div class="metric-card"><h4>MEAN TIME BETWEEN FAILURE (MTBF)</h4><p class="metric-value">${kpis_data.mtbf}</p></div>
//             <div class="metric-card"><h4>ZERO BREAKDOWN MACHINE RATE (ZBMR)</h4><p class="metric-value">${kpis_data.zbmr}</p></div>
//             </div>
//         </div>

//         <!-- NEW Maintenance Ticket Summary -->
//         <div class="section">
//           <h3 class="section-title">🛡️ MAINTENANCE TICKETS DUE</h3>
//           <div class="metrics-grid">
//             <div class="metric-card"><h4>TOTAL</h4><p class="metric-value">${ticket_analysis_data.TOTAL_BREAKDOWN_TICKETS}</p></div>
//             <div class="metric-card warning"><h4>CURRENT OVERDUE</h4><p class="metric-value">${ticket_analysis_data.NOT_STARTED}</p></div>
//             <div class="metric-card"><h4>IN PROGRESS</h4><p class="metric-value">${ticket_analysis_data.IN_REPAIR}</p></div>
//             <div class="metric-card"><h4>COMPLETED</h4><p class="metric-value">${ticket_analysis_data.PENDING_APPROVAL}</p></div>
//             <div class="metric-card"><h4>PMP</h4><p class="metric-value">${ticket_analysis_data.REPAIRED}</p></div>
//           </div>
//         </div>

//       `;

//     } catch (err) {
//       dashboard_div.innerHTML = `<p style="color:red;">Failed to load data</p>`;
//       console.error(err);
//     }
//   }

//   document.querySelector('#sync_btn').addEventListener('click', load_dashboard);
//   load_dashboard();
// });
