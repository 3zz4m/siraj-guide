# TV guide for official Arab channels

Every night GitHub builds `guide.xml.gz` (XMLTV, times in UTC) for beIN, Alkass, MBC, Shahid, OSN, Saudi and Egyptian channels. `report.md` says which channels have a guide, from where, and why the others have none.

There is no IPTV server, account, password or playlist in this project, and none is needed.

## دليل القنوات الرسمية
كل ليلة يبني GitHub ملف `guide.xml.gz` لقنوات بي إن والكأس وMBC وشاهد وOSN والقنوات السعودية والمصرية. ملف `report.md` يذكر القنوات التي لها دليل ومصدره، وسبب غياب البقية. لا يحوي المشروع أي خادم أو حساب أو كلمة مرور.

## Set up (once)
1. Put these files in a **public** repository of yours.
2. **Settings → Actions → General → Workflow permissions**: choose **Read and write permissions**, then **Save**.
3. **Actions → Build the TV guide → Run workflow**. It takes some minutes; then `guide.xml.gz` appears.
4. In the app: **Settings → Administration → TV guide report → My own guide (GitHub)**, type `your-name/your-repository`.

## What is checked
- A schedule that stands under two different channels is refused: somebody mixed them up.
- Placeholders and one title over and over are refused.
- elcinema.com shows other hours than it should. MBC 2, MBC MAX and MBC Action are on its pages and on MBC's own; the difference is measured every night and corrected, or elcinema is left out.
- A channel without a usable schedule today keeps its last good one.

## Sources and credit
| Source | Used for |
|---|---|
| [iptv-org/epg](https://github.com/iptv-org/epg) (Unlicense) | the programs that read the sites below |
| bein.com | beIN, Alkass |
| shahid.mbc.net | MBC, Shahid |
| osn.com | OSN, DMC, KSA Sports 1 |
| elcinema.com | Egyptian channels |
| [epgshare01.online](https://epgshare01.online) | Saudi, Rotana and more Egyptian channels |

The schedules belong to the broadcasters and sites named here. This is for your own viewing: do not sell it, and remove a source if its owner asks. The sites' terms could not be opened from where this was written; read them before you publish.

## Change something
`make_table.py` holds the channels. Change it, run `python3 make_table.py`, and put the site's own number for a new channel into `sites.tsv`.
