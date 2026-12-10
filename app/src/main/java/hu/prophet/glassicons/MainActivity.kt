package hu.prophet.glassicons

import android.app.Activity
import android.content.ClipData
import android.content.ClipboardManager
import android.content.ComponentName
import android.content.Intent
import android.content.pm.PackageManager
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.Drawable
import android.graphics.drawable.GradientDrawable
import android.os.Bundle
import android.view.Gravity
import android.view.View
import android.view.ViewGroup.LayoutParams.MATCH_PARENT
import android.view.ViewGroup.LayoutParams.WRAP_CONTENT
import android.widget.Button
import android.widget.ImageView
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView
import android.widget.Toast
import org.xmlpull.v1.XmlPullParser

class MainActivity : Activity() {

    private data class AppEntry(val label: String, val component: ComponentName, val icon: Drawable)

    private val dp get() = resources.displayMetrics.density
    private fun Int.px() = (this * dp).toInt()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        window.statusBarColor = Color.TRANSPARENT
        window.navigationBarColor = Color.TRANSPARENT

        val appfilter = readAppfilter()            // component -> drawable name
        val iconNames = readIconNames()
        val apps = loadApps()
        val missing = apps.filter { it.component.flattenToString() !in appfilter }

        val column = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(18.px(), 48.px(), 18.px(), 32.px())
        }

        column.addView(text(getString(R.string.app_name), 30f, bold = true))
        column.addView(text(getString(R.string.version_line, packageManager.getPackageInfo(packageName, 0).versionName ?: "", iconNames.size), 14f, alpha = 0.7f))
        column.addView(text(getString(R.string.how_to_apply), 14f, alpha = 0.85f).withTopMargin(10))

        // --- Icons ---
        column.addView(sectionTitle(getString(R.string.icons_title, iconNames.size)))
        column.addView(glassCard(iconGrid(iconNames)))

        // --- Apps on this phone ---
        column.addView(sectionTitle(getString(R.string.apps_title)))
        val appsCard = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        appsCard.addView(text(getString(R.string.apps_summary, apps.size - missing.size, apps.size), 15f))
        appsCard.addView(Button(this).apply {
            text = getString(R.string.copy_missing, missing.size)
            isAllCaps = false
            isEnabled = missing.isNotEmpty()
            setOnClickListener { shareMissing(missing) }
        }.withTopMargin(8))
        apps.sortedBy { it.component.flattenToString() in appfilter }.forEach { app ->
            appsCard.addView(appRow(app, appfilter[app.component.flattenToString()]))
        }
        column.addView(glassCard(appsCard))

        val scroll = ScrollView(this).apply {
            background = GradientDrawable(
                GradientDrawable.Orientation.TL_BR,
                intArrayOf(Color.parseColor("#1B2A4A"), Color.parseColor("#3A1F5C"), Color.parseColor("#0F1B2E"))
            )
            addView(column)
        }
        setContentView(scroll)
    }

    // ---------- data ----------

    private fun readAppfilter(): Map<String, String> {
        val map = HashMap<String, String>()
        val parser = resources.getXml(R.xml.appfilter)
        while (parser.next() != XmlPullParser.END_DOCUMENT) {
            if (parser.eventType == XmlPullParser.START_TAG && parser.name == "item") {
                val comp = parser.getAttributeValue(null, "component") ?: continue
                val drawable = parser.getAttributeValue(null, "drawable") ?: continue
                if (comp.startsWith("ComponentInfo{") && comp.endsWith("}")) {
                    map[comp.removePrefix("ComponentInfo{").removeSuffix("}")] = drawable
                }
            }
        }
        // flattenToString() writes ".Activity" short form when the activity is in the package
        return map.flatMap { (k, v) ->
            val cn = ComponentName.unflattenFromString(k)
            listOfNotNull(k to v, cn?.let { it.flattenToString() to v }, cn?.let { it.flattenToShortString() to v })
        }.toMap()
    }

    private fun readIconNames(): List<String> {
        val names = ArrayList<String>()
        val parser = resources.getXml(R.xml.drawable)
        while (parser.next() != XmlPullParser.END_DOCUMENT) {
            if (parser.eventType == XmlPullParser.START_TAG && parser.name == "item") {
                parser.getAttributeValue(null, "drawable")?.let { names += it }
            }
        }
        return names
    }

    private fun loadApps(): List<AppEntry> {
        val intent = Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER)
        return packageManager.queryIntentActivities(intent, PackageManager.MATCH_ALL)
            .filter { it.activityInfo.packageName != packageName }
            .map {
                AppEntry(
                    it.loadLabel(packageManager).toString(),
                    ComponentName(it.activityInfo.packageName, it.activityInfo.name),
                    it.loadIcon(packageManager)
                )
            }
            .sortedBy { it.label.lowercase() }
    }

    private fun iconId(name: String) = resources.getIdentifier(name, "drawable", packageName)

    /** label -> icon name; a key ending in * matches labels starting with it. */
    private fun readHints(): List<Pair<String, String>> =
        assets.open("hints.txt").bufferedReader().readLines()
            .mapNotNull { line ->
                val parts = line.split("|", limit = 2)
                if (parts.size == 2) parts[1].trim().lowercase() to parts[0].trim() else null
            }

    private fun suggestIcon(label: String, hints: List<Pair<String, String>>): String? {
        val l = label.lowercase()
        hints.firstOrNull { (key, _) -> key == l }?.let { return it.second }
        return hints.firstOrNull { (key, _) -> key.endsWith("*") && l.startsWith(key.dropLast(1)) }?.second
    }

    private fun shareMissing(missing: List<AppEntry>) {
        val hints = readHints()
        val (known, unknown) = missing.partition { suggestIcon(it.label, hints) != null }
        val lines = buildString {
            appendLine("# Glass Icons — missing apps (${missing.size})")
            appendLine("# Ready for tools/mapping.txt")
            known.forEach {
                appendLine("${suggestIcon(it.label, hints)}  ${it.component.packageName}/${it.component.className}    # ${it.label}")
            }
            if (unknown.isNotEmpty()) {
                appendLine()
                appendLine("# No icon yet (these keep their own logo on a glass tile):")
                unknown.forEach {
                    appendLine("# ?  ${it.component.packageName}/${it.component.className}    # ${it.label}")
                }
            }
        }
        val cm = getSystemService(ClipboardManager::class.java)
        cm.setPrimaryClip(ClipData.newPlainText("missing apps", lines))
        Toast.makeText(this, R.string.copied, Toast.LENGTH_SHORT).show()
        startActivity(Intent.createChooser(
            Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, lines), null
        ))
    }

    // ---------- views ----------

    private fun iconGrid(names: List<String>): View {
        val grid = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        names.chunked(4).forEach { row ->
            val r = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
            for (i in 0 until 4) {
                val name = row.getOrNull(i)
                val cell = LinearLayout(this).apply {
                    orientation = LinearLayout.VERTICAL
                    gravity = Gravity.CENTER_HORIZONTAL
                    setPadding(0, 8.px(), 0, 8.px())
                }
                if (name != null) {
                    cell.addView(ImageView(this).apply { setImageResource(iconId(name)) },
                        LinearLayout.LayoutParams(58.px(), 58.px()))
                    cell.addView(text(name, 11f, alpha = 0.8f).apply { gravity = Gravity.CENTER })
                }
                r.addView(cell, LinearLayout.LayoutParams(0, WRAP_CONTENT, 1f))
            }
            grid.addView(r)
        }
        return grid
    }

    private fun appRow(app: AppEntry, drawable: String?): View {
        val row = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            setPadding(0, 8.px(), 0, 8.px())
        }
        row.addView(ImageView(this).apply { setImageDrawable(app.icon) }, LinearLayout.LayoutParams(40.px(), 40.px()))
        val texts = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(12.px(), 0, 12.px(), 0)
        }
        texts.addView(text(app.label, 15f))
        texts.addView(text(app.component.flattenToShortString(), 10f, alpha = 0.55f))
        row.addView(texts, LinearLayout.LayoutParams(0, WRAP_CONTENT, 1f))
        if (drawable != null && iconId(drawable) != 0) {
            row.addView(ImageView(this).apply { setImageResource(iconId(drawable)) }, LinearLayout.LayoutParams(40.px(), 40.px()))
        } else {
            row.addView(text(getString(R.string.missing), 12f, alpha = 0.6f))
        }
        return row
    }

    private fun glassCard(content: View): View {
        val card = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(14.px(), 14.px(), 14.px(), 14.px())
            background = GradientDrawable().apply {
                cornerRadius = 26f * dp
                colors = intArrayOf(Color.argb(46, 255, 255, 255), Color.argb(20, 255, 255, 255))
                orientation = GradientDrawable.Orientation.TOP_BOTTOM
                setStroke((1.2f * dp).toInt().coerceAtLeast(1), Color.argb(90, 255, 255, 255))
            }
            addView(content)
        }
        return card.withTopMargin(10)
    }

    private fun sectionTitle(s: String) = text(s, 18f, bold = true).withTopMargin(26)

    private fun text(s: String, size: Float, bold: Boolean = false, alpha: Float = 1f) = TextView(this).apply {
        text = s
        textSize = size
        setTextColor(Color.WHITE)
        this.alpha = alpha
        if (bold) typeface = Typeface.DEFAULT_BOLD
    }

    private fun <T : View> T.withTopMargin(m: Int): T {
        layoutParams = LinearLayout.LayoutParams(MATCH_PARENT, WRAP_CONTENT).apply { topMargin = m.px() }
        return this
    }
}
