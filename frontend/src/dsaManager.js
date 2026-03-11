const GRADE_ORDER = ['A+', 'A', 'B', 'C', 'D', 'F']
const STORAGE_KEY = 'sgms_students_v1'

export default class StudentManager {
  constructor() {
    // Core storage: Array (list behavior) of Hash Maps (object records).
    this.students = []
    this.nextStudentId = 1

    const loadedFromStorage = this.loadFromStorage()
    if (!loadedFromStorage) {
      this.loadDemoData()
      this.saveToStorage()
    }
  }

  // O(m) time, O(1) extra space. m = number of marks.
  calculateAverage(marks) {
    if (!marks.length) {
      return 0
    }

    let total = 0
    for (let i = 0; i < marks.length; i += 1) {
      total += marks[i]
    }

    return Number((total / marks.length).toFixed(2))
  }

  // O(1) time, O(1) space.
  calculateGrade(average) {
    if (average >= 90 && average <= 100) return 'A+'
    if (average >= 80) return 'A'
    if (average >= 70) return 'B'
    if (average >= 60) return 'C'
    if (average >= 50) return 'D'
    return 'F'
  }

  // Dynamic array append. O(m) time (average calc), O(1) extra space.
  addStudent(name, marks, persist = true) {
    const average = this.calculateAverage(marks)
    const student = {
      id: this.nextStudentId,
      name: name.trim(),
      marks: [...marks],
      average,
      grade: this.calculateGrade(average),
    }

    this.students.push(student)
    this.nextStudentId += 1

    if (persist) {
      this.saveToStorage()
    }

    return student
  }

  // O(n) time, O(n) space for shallow copy.
  getAllStudents() {
    return this.students.map((student) => ({ ...student, marks: [...student.marks] }))
  }

  // Bubble Sort: O(n^2) time, O(1) extra swap space (on working copy).
  bubbleSortStudents(descending = false, collectSteps = false) {
    const sortedStudents = this.getAllStudents()
    const steps = []
    const n = sortedStudents.length

    for (let i = 0; i < n; i += 1) {
      let swapped = false

      for (let j = 0; j < n - i - 1; j += 1) {
        const left = sortedStudents[j].average
        const right = sortedStudents[j + 1].average

        let shouldSwap = left > right
        if (descending) {
          shouldSwap = left < right
        }

        if (shouldSwap) {
          if (collectSteps) {
            steps.push(
              `Pass ${i + 1}: swap ${sortedStudents[j].name} (${left}) with ${sortedStudents[j + 1].name} (${right})`,
            )
          }

          const temp = sortedStudents[j]
          sortedStudents[j] = sortedStudents[j + 1]
          sortedStudents[j + 1] = temp
          swapped = true
        }
      }

      if (!swapped) {
        if (collectSteps) {
          steps.push(`Pass ${i + 1}: no swaps, list is sorted.`)
        }
        break
      }
    }

    return { sortedStudents, steps }
  }

  // Linear Search: O(n) time, O(k) output space.
  linearSearchByName(query) {
    const normalized = query.trim().toLowerCase()
    const matches = []

    for (let i = 0; i < this.students.length; i += 1) {
      if (this.students[i].name.toLowerCase().includes(normalized)) {
        matches.push({ ...this.students[i], marks: [...this.students[i].marks] })
      }
    }

    return matches
  }

  // Binary Search after sorting.
  // Prep: O(n^2) (bubble sort), Search: O(log n), Space: O(n).
  binarySearchByAverage(targetAverage) {
    const { sortedStudents } = this.bubbleSortStudents(false, false)

    let left = 0
    let right = sortedStudents.length - 1
    let foundIndex = -1

    while (left <= right) {
      const mid = Math.floor((left + right) / 2)
      const midValue = sortedStudents[mid].average

      if (midValue === targetAverage) {
        foundIndex = mid
        break
      }

      if (midValue < targetAverage) {
        left = mid + 1
      } else {
        right = mid - 1
      }
    }

    if (foundIndex === -1) {
      return []
    }

    const results = [{ ...sortedStudents[foundIndex], marks: [...sortedStudents[foundIndex].marks] }]

    let cursor = foundIndex - 1
    while (cursor >= 0 && sortedStudents[cursor].average === targetAverage) {
      results.push({ ...sortedStudents[cursor], marks: [...sortedStudents[cursor].marks] })
      cursor -= 1
    }

    cursor = foundIndex + 1
    while (cursor < sortedStudents.length && sortedStudents[cursor].average === targetAverage) {
      results.push({ ...sortedStudents[cursor], marks: [...sortedStudents[cursor].marks] })
      cursor += 1
    }

    return results
  }

  // O(n + m) time, O(1) extra.
  updateStudentMarks(studentId, newMarks) {
    for (let i = 0; i < this.students.length; i += 1) {
      if (this.students[i].id === studentId) {
        this.students[i].marks = [...newMarks]
        this.students[i].average = this.calculateAverage(newMarks)
        this.students[i].grade = this.calculateGrade(this.students[i].average)
        this.saveToStorage()
        return { ...this.students[i], marks: [...this.students[i].marks] }
      }
    }

    return null
  }

  // O(n) time due to scan + internal shift, O(1) extra.
  deleteStudentById(studentId) {
    for (let i = 0; i < this.students.length; i += 1) {
      if (this.students[i].id === studentId) {
        this.students.splice(i, 1)
        this.saveToStorage()
        return true
      }
    }

    return false
  }

  // Single-pass stats: O(n) time, O(1) extra for fixed grade keys.
  getStatistics() {
    const totalStudents = this.students.length
    const gradeBreakdown = {
      'A+': 0,
      A: 0,
      B: 0,
      C: 0,
      D: 0,
      F: 0,
    }

    if (totalStudents === 0) {
      return {
        totalStudents: 0,
        classAverage: 0,
        highestScorer: null,
        lowestScorer: null,
        gradeBreakdown,
      }
    }

    let runningTotal = 0
    let highestScorer = this.students[0]
    let lowestScorer = this.students[0]

    for (let i = 0; i < this.students.length; i += 1) {
      const student = this.students[i]
      runningTotal += student.average

      if (student.average > highestScorer.average) {
        highestScorer = student
      }
      if (student.average < lowestScorer.average) {
        lowestScorer = student
      }

      gradeBreakdown[student.grade] += 1
    }

    return {
      totalStudents,
      classAverage: Number((runningTotal / totalStudents).toFixed(2)),
      highestScorer: { ...highestScorer, marks: [...highestScorer.marks] },
      lowestScorer: { ...lowestScorer, marks: [...lowestScorer.marks] },
      gradeBreakdown,
    }
  }

  loadDemoData() {
    const demoStudents = [
      ['Aarav Sharma', [88, 92, 79, 85]],
      ['Meera Iyer', [95, 91, 97, 93]],
      ['Rohan Verma', [67, 72, 70, 69]],
      ['Ananya Gupta', [54, 58, 51, 56]],
      ['Kabir Khan', [42, 48, 44, 46]],
      ['Isha Nair', [76, 81, 73, 78]],
    ]

    for (let i = 0; i < demoStudents.length; i += 1) {
      this.addStudent(demoStudents[i][0], demoStudents[i][1], false)
    }
  }

  loadFromStorage() {
    if (typeof window === 'undefined' || !window.localStorage) {
      return false
    }

    try {
      const rawValue = window.localStorage.getItem(STORAGE_KEY)
      if (!rawValue) {
        return false
      }

      const parsed = JSON.parse(rawValue)
      if (!parsed || !Array.isArray(parsed.students)) {
        return false
      }

      const normalizedStudents = []
      let maxId = 0

      for (let i = 0; i < parsed.students.length; i += 1) {
        const rawStudent = parsed.students[i]
        if (!rawStudent || typeof rawStudent !== 'object') {
          continue
        }

        const numericId = Number(rawStudent.id)
        const studentId = Number.isInteger(numericId) && numericId > 0 ? numericId : maxId + 1
        const studentName = typeof rawStudent.name === 'string' ? rawStudent.name.trim() : ''
        const marks = Array.isArray(rawStudent.marks)
          ? rawStudent.marks
              .map((mark) => Number(mark))
              .filter((mark) => Number.isFinite(mark) && mark >= 0 && mark <= 100)
          : []

        if (!studentName || !marks.length) {
          continue
        }

        const average = this.calculateAverage(marks)
        const grade = this.calculateGrade(average)

        normalizedStudents.push({
          id: studentId,
          name: studentName,
          marks,
          average,
          grade,
        })

        if (studentId > maxId) {
          maxId = studentId
        }
      }

      if (!normalizedStudents.length) {
        return false
      }

      this.students = normalizedStudents
      const nextFromStorage = Number(parsed.nextStudentId)
      this.nextStudentId =
        Number.isInteger(nextFromStorage) && nextFromStorage > maxId ? nextFromStorage : maxId + 1

      return true
    } catch (error) {
      return false
    }
  }

  saveToStorage() {
    if (typeof window === 'undefined' || !window.localStorage) {
      return
    }

    const payload = {
      students: this.students,
      nextStudentId: this.nextStudentId,
    }

    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(payload))
  }

  getGradeOrder() {
    return [...GRADE_ORDER]
  }
}
