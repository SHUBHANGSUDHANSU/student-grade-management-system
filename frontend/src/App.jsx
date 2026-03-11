import { useMemo, useRef, useState } from 'react'
import StudentManager from './dsaManager'

function parseMarks(rawInput) {
  const chunks = rawInput.split(',')
  const marks = []

  for (let i = 0; i < chunks.length; i += 1) {
    const value = chunks[i].trim()
    if (!value) {
      continue
    }

    const numeric = Number(value)
    if (Number.isNaN(numeric) || numeric < 0 || numeric > 100) {
      throw new Error('Marks must be numbers between 0 and 100.')
    }
    marks.push(numeric)
  }

  if (!marks.length) {
    throw new Error('Enter at least one valid mark.')
  }

  return marks
}

function gradeClass(grade) {
  if (grade === 'A+') return 'badge-aplus'
  if (grade === 'A') return 'badge-a'
  if (grade === 'B') return 'badge-b'
  if (grade === 'C') return 'badge-c'
  if (grade === 'D') return 'badge-d'
  return 'badge-f'
}

export default function App() {
  const managerRef = useRef(new StudentManager())

  const [nameInput, setNameInput] = useState('')
  const [marksInput, setMarksInput] = useState('')
  const [idInput, setIdInput] = useState('')
  const [searchNameInput, setSearchNameInput] = useState('')
  const [searchAverageInput, setSearchAverageInput] = useState('')

  const [students, setStudents] = useState(managerRef.current.getAllStudents())
  const [stats, setStats] = useState(managerRef.current.getStatistics())
  const [status, setStatus] = useState('Ready. Demo dataset loaded.')
  const [swapSteps, setSwapSteps] = useState([])

  const gradeOrder = useMemo(() => managerRef.current.getGradeOrder(), [])

  const refreshAll = () => {
    setStudents(managerRef.current.getAllStudents())
    setStats(managerRef.current.getStatistics())
  }

  const handleAddStudent = () => {
    try {
      if (!nameInput.trim()) {
        throw new Error('Student name is required.')
      }

      const marks = parseMarks(marksInput)
      const student = managerRef.current.addStudent(nameInput, marks)

      refreshAll()
      setSwapSteps([])
      setNameInput('')
      setMarksInput('')
      setStatus(
        `DSA: Array Append + Hash Map Insert | Added ${student.name} (ID ${student.id}, Avg ${student.average})`,
      )
    } catch (error) {
      setStatus(`Input Error: ${error.message}`)
    }
  }

  const handleViewAll = () => {
    setStudents(managerRef.current.getAllStudents())
    setSwapSteps([])
    setStatus('DSA: Linear Traversal O(n) | Displayed all students')
  }

  const handleRank = (descending) => {
    const { sortedStudents, steps } = managerRef.current.bubbleSortStudents(descending, true)
    setStudents(sortedStudents)
    setSwapSteps(steps)
    setStatus(
      `DSA: Bubble Sort O(n^2) | ${descending ? 'Descending' : 'Ascending'} ranking | Steps: ${steps.length}`,
    )
  }

  const handleSearchName = () => {
    const query = searchNameInput.trim()
    const matches = managerRef.current.linearSearchByName(query)
    setStudents(matches)
    setSwapSteps([])
    setStatus(`DSA: Linear Search O(n) | Query '${query}' | Matches ${matches.length}`)
  }

  const handleSearchAverage = () => {
    const target = Number(searchAverageInput)
    if (Number.isNaN(target)) {
      setStatus('Input Error: Enter a valid numeric average for binary search.')
      return
    }

    const matches = managerRef.current.binarySearchByAverage(target)
    setStudents(matches)
    setSwapSteps([])
    setStatus(
      `DSA: Bubble Sort O(n^2) + Binary Search O(log n) | Avg ${target.toFixed(2)} | Matches ${matches.length}`,
    )
  }

  const handleUpdateMarks = () => {
    try {
      const studentId = Number(idInput)
      if (!Number.isInteger(studentId) || studentId <= 0) {
        throw new Error('Enter a valid positive integer student ID.')
      }

      const marks = parseMarks(marksInput)
      const updatedStudent = managerRef.current.updateStudentMarks(studentId, marks)

      if (!updatedStudent) {
        setStatus(`No student found for ID ${studentId}.`)
        return
      }

      refreshAll()
      setSwapSteps([])
      setStatus(
        `DSA: Linear Search O(n) + Update | Updated ID ${studentId} => Avg ${updatedStudent.average}, Grade ${updatedStudent.grade}`,
      )
    } catch (error) {
      setStatus(`Input Error: ${error.message}`)
    }
  }

  const handleDeleteStudent = () => {
    const studentId = Number(idInput)
    if (!Number.isInteger(studentId) || studentId <= 0) {
      setStatus('Input Error: Enter a valid positive integer student ID.')
      return
    }

    const deleted = managerRef.current.deleteStudentById(studentId)
    if (!deleted) {
      setStatus(`No student found for ID ${studentId}.`)
      return
    }

    refreshAll()
    setSwapSteps([])
    setStatus(`DSA: Linear Search O(n) + Array Deletion Shift | Deleted ID ${studentId}`)
  }

  const handleShowStats = () => {
    setStats(managerRef.current.getStatistics())
    setStatus('DSA: Single-pass O(n) statistics + hash map grade counters')
  }

  return (
    <div className="page-shell">
      <header className="hero-card">
        <div>
          <p className="eyebrow">Grade Tracker</p>
          <h1>Student Grade Management System</h1>
          <p className="subtitle">Manual Bubble Sort, Linear Search, and Binary Search implementation.</p>
        </div>
        <div className="status-pill">{status}</div>
      </header>

      <section className="panel explanation-card">
        <div className="explanation-head">
          <h2>Project Explanation</h2>
          <p>
            This application manages student records using a list of objects. Every feature is tied to a
            core DSA concept so you can understand how data is stored, searched, sorted, and analyzed.
          </p>
        </div>

        <div className="explanation-grid">
          <article className="explanation-item">
            <h3>Data Storage</h3>
            <p>
              Students are stored as array records with fields: <code>id</code>, <code>name</code>,{' '}
              <code>marks</code>, <code>average</code>, and <code>grade</code>.
            </p>
          </article>

          <article className="explanation-item">
            <h3>Sorting</h3>
            <p>
              Ranking uses manual Bubble Sort in ascending or descending order, and the latest swap steps
              are shown for learning.
            </p>
          </article>

          <article className="explanation-item">
            <h3>Searching</h3>
            <p>
              Name lookup uses Linear Search (partial match). Average lookup uses Binary Search after sorting.
            </p>
          </article>

          <article className="explanation-item">
            <h3>Statistics</h3>
            <p>
              Class statistics are computed in one pass: total count, class average, highest/lowest scorer,
              and grade distribution.
            </p>
          </article>
        </div>

        <div className="complexity-box">
          <h3>Time Complexity Summary</h3>
          <ul className="complexity-list">
            <li>Bubble Sort: O(n^2) time, O(1) swap space</li>
            <li>Linear Search (by name): O(n)</li>
            <li>Binary Search (by average): O(log n) after sorting</li>
            <li>Single-pass Statistics: O(n)</li>
          </ul>
        </div>
      </section>

      <main className="layout-grid">
        <aside className="panel sidebar-card">
          <h2>Actions</h2>

          <label htmlFor="name">Student Name</label>
          <input
            id="name"
            value={nameInput}
            onChange={(event) => setNameInput(event.target.value)}
            placeholder="Enter full name"
          />

          <label htmlFor="marks">Marks (comma-separated)</label>
          <input
            id="marks"
            value={marksInput}
            onChange={(event) => setMarksInput(event.target.value)}
            placeholder="88, 92, 79, 85"
          />

          <label htmlFor="student-id">Student ID (update/delete)</label>
          <input
            id="student-id"
            value={idInput}
            onChange={(event) => setIdInput(event.target.value)}
            placeholder="1"
          />

          <div className="button-grid">
            <button type="button" onClick={handleAddStudent}>Add Student</button>
            <button type="button" onClick={handleViewAll}>View All</button>
            <button type="button" onClick={() => handleRank(false)}>Rank Asc</button>
            <button type="button" onClick={() => handleRank(true)}>Rank Desc</button>
            <button type="button" onClick={handleUpdateMarks}>Update Marks</button>
            <button type="button" onClick={handleDeleteStudent}>Delete by ID</button>
          </div>

          <label htmlFor="search-name">Search Name (Linear Search)</label>
          <input
            id="search-name"
            value={searchNameInput}
            onChange={(event) => setSearchNameInput(event.target.value)}
            placeholder="Partial name"
          />
          <button type="button" className="full-width" onClick={handleSearchName}>Search by Name</button>

          <label htmlFor="search-average">Search Average (Binary Search)</label>
          <input
            id="search-average"
            value={searchAverageInput}
            onChange={(event) => setSearchAverageInput(event.target.value)}
            placeholder="94"
          />
          <button type="button" className="full-width" onClick={handleSearchAverage}>Search by Average</button>
          <button type="button" className="full-width secondary" onClick={handleShowStats}>Refresh Statistics</button>
        </aside>

        <section className="panel table-card">
          <div className="table-head">
            <h2>Student Records</h2>
            <span>{students.length} visible</span>
          </div>

          <div className="table-scroll">
            <table>
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Name</th>
                  <th>Marks</th>
                  <th>Average</th>
                  <th>Grade</th>
                </tr>
              </thead>
              <tbody>
                {students.length ? (
                  students.map((student, index) => (
                    <tr key={student.id} style={{ animationDelay: `${index * 35}ms` }}>
                      <td>{student.id}</td>
                      <td>{student.name}</td>
                      <td>{student.marks.join(', ')}</td>
                      <td>{student.average.toFixed(2)}</td>
                      <td>
                        <span className={`grade-badge ${gradeClass(student.grade)}`}>{student.grade}</span>
                      </td>
                    </tr>
                  ))
                ) : (
                  <tr>
                    <td colSpan={5} className="empty-row">No records found for this view.</td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>

          <div className="stats-grid">
            <article className="stat-card">
              <h3>Total Students</h3>
              <p>{stats.totalStudents}</p>
            </article>
            <article className="stat-card">
              <h3>Class Average</h3>
              <p>{stats.classAverage.toFixed(2)}</p>
            </article>
            <article className="stat-card">
              <h3>Highest</h3>
              <p>{stats.highestScorer ? `${stats.highestScorer.name} (${stats.highestScorer.average.toFixed(2)})` : 'N/A'}</p>
            </article>
            <article className="stat-card">
              <h3>Lowest</h3>
              <p>{stats.lowestScorer ? `${stats.lowestScorer.name} (${stats.lowestScorer.average.toFixed(2)})` : 'N/A'}</p>
            </article>
          </div>

          <div className="grade-breakdown">
            <h3>Grade Breakdown</h3>
            <div className="grade-row">
              {gradeOrder.map((grade) => (
                <div key={grade} className={`grade-count ${gradeClass(grade)}`}>
                  <span>{grade}</span>
                  <strong>{stats.gradeBreakdown[grade]}</strong>
                </div>
              ))}
            </div>
          </div>

          <div className="swap-log">
            <h3>Bubble Sort Steps (latest ranking)</h3>
            {swapSteps.length ? (
              <ol>
                {swapSteps.slice(0, 24).map((step, index) => (
                  <li key={`${step}-${index}`}>{step}</li>
                ))}
              </ol>
            ) : (
              <p>No sorting steps to display.</p>
            )}
          </div>
        </section>
      </main>
    </div>
  )
}
