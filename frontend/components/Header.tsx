"use client"

import Link from "next/link"
import { usePathname } from "next/navigation"
import { Brain, ChevronRight, Menu } from "lucide-react"
import { useState } from "react"
import { Button } from "@/components/ui/button"
import { ThemeToggle } from "@/components/theme-toggle"

const NAV_ITEMS: Array<{ href: string; label: string }> = [
  { href: "/career-forecasting", label: "Career Forecasting" },
  { href: "/skill-gap", label: "Skill Analysis" },
  { href: "/cultural-match", label: "Culture Match" },
]

export function Header() {
  const pathname = usePathname()
  const [open, setOpen] = useState(false)

  return (
    <header className="bg-white dark:bg-slate-900 border-b border-slate-200 dark:border-slate-800 sticky top-0 z-50 transition-all duration-300 m-0 p-0 backdrop-blur-md">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          {/* Brand */}
          <Link href="/" className="flex items-center space-x-3">
            <div className="w-9 h-9 bg-gradient-to-r from-green-500 to-emerald-500 rounded-xl flex items-center justify-center shadow-lg animate-glow-teal">
              <Brain className="w-5 h-5 text-slate-900" />
            </div>
            <span className="text-lg font-bold bg-gradient-to-r from-green-600 to-emerald-500 bg-clip-text text-transparent dark:from-emerald-400 dark:to-green-400">
              NextLeap
            </span>
          </Link>

          {/* Desktop nav */}
          <nav className="hidden md:flex items-center gap-6">
            {NAV_ITEMS.map((item) => {
              const isActive = pathname?.startsWith(item.href)
              return (
                <Link
                  key={item.href}
                  href={item.href}
                  className={`text-sm font-medium transition-all duration-200 relative group ${
                    isActive ? "text-green-600 dark:text-green-400" : "text-slate-700 dark:text-slate-300 hover:text-green-600 dark:hover:text-green-400"
                  }`}
                >
                  {item.label}
                  <span className="absolute -bottom-1 left-0 w-0 h-0.5 bg-gradient-to-r from-green-500 to-emerald-500 transition-all duration-300 group-hover:w-full" />
                </Link>
              )
            })}
            <ThemeToggle />
            <Link href="/career-forecasting">
              <Button
                variant="outline"
                size="sm"
                className="bg-white dark:bg-slate-800 border-green-500/30 hover:border-green-500 hover:bg-green-50 dark:hover:bg-green-500/10 text-green-600 dark:text-green-400 dark:border-green-500/30 dark:hover:border-green-500 transition-all duration-200 font-medium"
              >
                Get Started
                <ChevronRight className="w-4 h-4 ml-1" />
              </Button>
            </Link>
          </nav>

          {/* Mobile actions */}
          <div className="md:hidden flex items-center gap-2">
            <ThemeToggle />
            <Button variant="outline" size="icon" className="bg-white dark:bg-slate-800 border-slate-200 dark:border-slate-700" onClick={() => setOpen((v) => !v)}>
              <Menu className="w-5 h-5" />
            </Button>
          </div>
        </div>
      </div>

      {/* Mobile menu */}
      {open && (
        <div className="md:hidden border-t border-slate-200 dark:border-slate-800">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-3 space-y-2">
            {NAV_ITEMS.map((item) => (
              <Link
                key={item.href}
                href={item.href}
                onClick={() => setOpen(false)}
                className="block py-2 text-slate-700 dark:text-slate-200 hover:text-green-600 dark:hover:text-green-400 transition-colors"
              >
                {item.label}
              </Link>
            ))}
            <Link href="/career-forecasting" onClick={() => setOpen(false)}>
              <Button className="w-full bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700 dark:from-green-500 dark:to-emerald-500 dark:hover:from-green-600 dark:hover:to-emerald-600 text-white dark:text-slate-900 font-semibold">
                Get Started
              </Button>
            </Link>
          </div>
        </div>
      )}
    </header>
  )
}

export default Header


