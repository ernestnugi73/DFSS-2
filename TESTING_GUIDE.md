# Frontend Testing Guide

## Quick Start Testing Checklist

### Analytics Dashboard Tests (`/analytics`)

#### ✅ Real-Time Metrics
- [ ] Page loads without errors
- [ ] 6 metric cards display (Total Operations, Success Rate, Throughput, Response Time, Error Rate, Active Users)
- [ ] Trend indicators show ↑ or ↓ based on data
- [ ] Metrics update every 5 seconds when streaming

#### ✅ System Health Monitoring
- [ ] CPU Usage progress bar displays with color:
  - [ ] Green when <50%
  - [ ] Yellow when 50-80%
  - [ ] Red when >80%
- [ ] Memory Usage displays with same color scheme
- [ ] Disk Usage shows critical alert at >85%
- [ ] Network I/O displays current Mbps

#### ✅ Charts & Visualizations
- [ ] Throughput chart loads and shows trend line
- [ ] Operations chart shows distribution (doughnut)
- [ ] Success rates chart shows bars for each operation type
- [ ] Response times chart compares upload vs. download

#### ✅ Recommendations Engine
- [ ] Recommendations box displays below charts
- [ ] Shows "System Healthy" when metrics are normal
- [ ] Shows warnings for high CPU/memory/disk
- [ ] Shows danger alerts for critical states

#### ✅ Time Range Selection
- [ ] "1 Hour" button loads data for last hour
- [ ] "24 Hours" button loads data for last 24 hours
- [ ] "7 Days" button loads data for last 7 days
- [ ] "30 Days" button loads data for last 30 days

#### ✅ Export Functionality
- [ ] Export button is visible
- [ ] Can select format: JSON, CSV, PDF, Excel
- [ ] Can select time range in export modal
- [ ] Export downloads correct file format

---

### Logs Viewer Tests (`/logs`)

#### ✅ Log Statistics
- [ ] "Total Logs" card shows accurate count
- [ ] "Info" card shows correct info log count
- [ ] "Warnings" card shows correct warning count
- [ ] "Errors" card shows correct error count
- [ ] "Debug" card shows correct debug count
- [ ] "Status" card shows "Connected" or appropriate status

#### ✅ Component Statistics Panel
- [ ] "Show Component Stats" button visible
- [ ] Clicking button reveals component statistics
- [ ] Shows up to 6 most active components
- [ ] Each component shows:
  - [ ] Total log count
  - [ ] Error count
  - [ ] Warning count
  - [ ] Error/Warning rate progress bar
- [ ] Clicking button again hides component stats
- [ ] Button text changes to "Hide Component Stats"

#### ✅ Log Stream Control
- [ ] "Start Stream" button connects to log stream
- [ ] Status changes to "Connected" (green)
- [ ] "Pause" button stops the stream
- [ ] Status changes to "Paused" (yellow)
- [ ] New logs appear in real-time when streaming

#### ✅ Log Filtering
- [ ] Level filter shows: All Levels, Debug, Info, Warning, Error
- [ ] Selecting level filters logs accordingly
- [ ] Component filter shows all components
- [ ] Selecting component filters logs accordingly
- [ ] Time range filter works correctly
- [ ] Filters can be combined (AND logic)

#### ✅ Log Details Modal
- [ ] Clicking any log entry opens details modal
- [ ] Modal shows: timestamp, level, component, source, thread, user, message
- [ ] "Copy" button copies log message to clipboard
- [ ] Extra metadata displayed if present
- [ ] Close button dismisses modal

#### ✅ Search Functionality
- [ ] "Search" button reveals search input
- [ ] Type text and press Enter to search
- [ ] Results filter logs by message content
- [ ] "Clear Search" button resets search

#### ✅ Export
- [ ] Export button visible
- [ ] Export modal shows format options
- [ ] Export modal shows time range options
- [ ] Export modal shows level filter
- [ ] Export modal shows metadata checkbox
- [ ] File downloads when confirmed

#### ✅ Auto-Scroll
- [ ] "Auto-scroll" checkbox checked by default
- [ ] New logs scroll into view automatically
- [ ] Unchecking checkbox stops auto-scroll
- [ ] Manual scroll position maintained when unchecked
- [ ] Rechecking re-enables auto-scroll

---

## Integration Tests

### Backend Integration
- [ ] `/stream/metrics` endpoint returns proper JSON structure
- [ ] `/api/analytics?hours=X` returns analytics data
- [ ] `/stream/logs` endpoint streams logs correctly
- [ ] `/api/logs?count=100` returns log history
- [ ] `/api/logs/export` works with POST data

### Frontend Integration
- [ ] analytics.js loads without errors in browser console
- [ ] logs.js loads without errors in browser console
- [ ] EventSource connections show in browser DevTools
- [ ] No CORS errors in browser console
- [ ] All AJAX requests have correct headers

---

## Performance Tests

### Memory Management
- [ ] Logs viewer keeps only last 1000 logs in memory
- [ ] No memory leaks when streaming for long periods
- [ ] Page doesn't slow down with many logs

### Real-Time Responsiveness
- [ ] Metrics update within 5 seconds of backend change
- [ ] Logs appear within 1 second of generation
- [ ] Charts update smoothly without freezing UI

---

## Troubleshooting Guide

### Issue: Metrics not updating
- **Check**: Is `/stream/metrics` endpoint running?
- **Check**: Is browser console showing EventSource errors?
- **Fix**: Refresh page and try again

### Issue: No logs appearing
- **Check**: Is "Start Stream" button clicked?
- **Check**: Is status showing "Connected"?
- **Fix**: Click "Pause" then "Start Stream" to reconnect

### Issue: Component stats don't show
- **Check**: Are there logs from multiple components?
- **Check**: Did you click "Show Component Stats" button?
- **Fix**: Generate some logs first, then toggle stats

### Issue: Export fails
- **Check**: Is `/api/logs/export` endpoint implemented?
- **Check**: Is backend service running?
- **Fix**: Check browser console for specific error

---

## Browser Compatibility

### Tested & Supported
- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+

### Required Features
- EventSource API (for streaming)
- Chart.js library
- Bootstrap 5 CSS
- ES6 JavaScript support

